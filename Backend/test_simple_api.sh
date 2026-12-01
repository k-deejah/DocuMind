#!/bin/bash
# Test script for simple_api.py

echo "🧪 Testing DocuMind Simple API"
echo "================================"
echo ""

# Base URL
API_URL="http://localhost:8001"

# Test 1: Check API is running
echo "Test 1: Check API status"
curl -s "$API_URL/" | python -m json.tool
echo ""

# Test 2: Get status
echo "Test 2: Get document store status"
curl -s "$API_URL/status" | python -m json.tool
echo ""

# Test 3: Upload a document
echo "Test 3: Upload sample PDF"
curl -s -X POST "$API_URL/upload" \
  -F "file=@sample.pdf" | python -m json.tool
echo ""

# Test 4: Search documents
echo "Test 4: Search for content"
curl -s -X POST "$API_URL/search?query=malaria&top_k=3" | python -m json.tool
echo ""

echo "✅ All tests completed!"
