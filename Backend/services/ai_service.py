"""
AI Service for document processing and question answering
Supports OpenAI and Anthropic Claude
"""
import os
from typing import List, Dict, Optional
from dotenv import load_dotenv
import pymupdf

load_dotenv()

# AI Configuration
AI_PROVIDER = os.getenv("AI_PROVIDER", "openai")  # openai or anthropic
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
DEFAULT_MODEL = os.getenv("AI_MODEL", "gpt-4o-mini")  # or claude-3-5-sonnet-20241022


class AIService:
    """Handles AI-powered document processing and question answering"""

    def __init__(self):
        self.provider = AI_PROVIDER
        self.client = None

        try:
            if self.provider == "openai" and OPENAI_API_KEY:
                from openai import OpenAI
                self.client = OpenAI(api_key=OPENAI_API_KEY)
                self.model = DEFAULT_MODEL if DEFAULT_MODEL.startswith("gpt") else "gpt-4o-mini"

            elif self.provider == "anthropic" and ANTHROPIC_API_KEY:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=ANTHROPIC_API_KEY)
                self.model = DEFAULT_MODEL if DEFAULT_MODEL.startswith("claude") else "claude-3-5-sonnet-20241022"

        except ImportError as e:
            print(f"Warning: AI provider libraries not installed. Install with: pip install openai anthropic")
            print(f"Error: {e}")

        if not self.client:
            print("Warning: No AI provider configured. Set OPENAI_API_KEY or ANTHROPIC_API_KEY in .env")

    async def extract_text_from_pdf(self, pdf_content: bytes) -> str:
        """
        Extract text from PDF file
        
        Args:
            pdf_content: PDF file content as bytes
            
        Returns:
            str: Extracted text
        """
        try:
            doc = pymupdf.open(stream=pdf_content, filetype="pdf")
            text = ""

            for page_num in range(len(doc)):
                page = doc[page_num]
                text += f"\n--- Page {page_num + 1} ---\n"
                text += page.get_text()

            doc.close()
            return text.strip()

        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {str(e)}")

    async def summarize_document(self, text: str) -> str:
        """
        Generate a summary of document content
        
        Args:
            text: Document text
            
        Returns:
            str: Summary
        """
        if not self.client:
            return "AI service not configured. Please set API keys in .env file."

        prompt = f"""Please provide a concise summary of the following document content:

{text[:4000]}  # Limit context

Summary should highlight:
- Main topics and themes
- Key points and findings
- Important details

Summary:"""

        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant that summarizes documents clearly and concisely."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=500,
                    temperature=0.3
                )
                return response.choices[0].message.content

            elif self.provider == "anthropic":
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=500,
                    temperature=0.3,
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                return response.content[0].text

        except Exception as e:
            return f"Error generating summary: {str(e)}"

    async def answer_question(
        self,
        question: str,
        document_text: str,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> str:
        """
        Answer a question about the document
        
        Args:
            question: User's question
            document_text: Full document text for context
            conversation_history: Previous messages for context
            
        Returns:
            str: AI-generated answer
        """
        if not self.client:
            return "AI service not configured. Please set API keys in .env file."

        # Build context from document (limit to avoid token limits)
        max_context_length = 3000
        context = document_text[:max_context_length]
        if len(document_text) > max_context_length:
            context += "\n\n[Document truncated for length...]"

        system_message = """You are DocuMind, an AI assistant specialized in analyzing and answering questions about documents.

Your role:
- Answer questions based ONLY on the provided document content
- Be precise and cite specific information from the document
- If the answer isn't in the document, clearly state that
- Provide clear, well-structured responses
- Use quotes from the document when relevant"""

        try:
            if self.provider == "openai":
                messages = [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": f"Document content:\n\n{context}"}
                ]

                # Add conversation history if provided
                if conversation_history:
                    for msg in conversation_history[-6:]:  # Last 3 exchanges
                        messages.append({
                            "role": msg["role"],
                            "content": msg["content"]
                        })

                messages.append({"role": "user", "content": question})

                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    max_tokens=1000,
                    temperature=0.2
                )
                return response.choices[0].message.content

            elif self.provider == "anthropic":
                # Anthropic Claude API format
                prompt = f"""{system_message}

Document content:
{context}

"""
                # Add conversation history
                messages = []
                if conversation_history:
                    for msg in conversation_history[-6:]:
                        messages.append({
                            "role": msg["role"],
                            "content": msg["content"]
                        })

                messages.append({"role": "user", "content": f"{prompt}\n\nQuestion: {question}"})

                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=1000,
                    temperature=0.2,
                    messages=messages
                )
                return response.content[0].text

        except Exception as e:
            return f"Error processing question: {str(e)}"

    async def extract_key_information(self, text: str) -> Dict[str, any]:
        """
        Extract structured information from document
        
        Args:
            text: Document text
            
        Returns:
            Dict: Extracted information (entities, dates, etc.)
        """
        if not self.client:
            return {"error": "AI service not configured"}

        prompt = f"""Analyze the following document and extract:
- Key entities (people, organizations, locations)
- Important dates
- Main topics/categories
- Document type (report, article, contract, etc.)

Document (first 2000 chars):
{text[:2000]}

Provide the extraction in a structured format."""

        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a document analysis expert."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=500,
                    temperature=0.1
                )
                return {"analysis": response.choices[0].message.content}

            elif self.provider == "anthropic":
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=500,
                    temperature=0.1,
                    messages=[{"role": "user", "content": prompt}]
                )
                return {"analysis": response.content[0].text}

        except Exception as e:
            return {"error": str(e)}


# Global AI service instance
ai_service = AIService()
