import { createContext, useContext, useState, useEffect, type ReactNode } from 'react';
import api from '../services/api';

interface User {
  email: string;
  full_name: string;
  created_at: string;
  is_active: boolean;
}

interface AuthContextType {
  user: User | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<{ success: boolean; error?: string }>;
  register: (email: string, fullName: string, password: string) => Promise<{ success: boolean; error?: string }>;
  logout: () => void;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is already logged in
    const checkAuth = async () => {
      const token = api.getToken();
      if (token) {
        const response = await api.getCurrentUser();
        if (response.data) {
          setUser(response.data);
        } else {
          api.logout();
        }
      }
      setLoading(false);
    };

    checkAuth();
  }, []);

  const login = async (email: string, password: string) => {
    const response = await api.login(email, password);
    
    if (response.data) {
      const userResponse = await api.getCurrentUser();
      if (userResponse.data) {
        setUser(userResponse.data);
        return { success: true };
      }
    }

    return { success: false, error: response.error || 'Login failed' };
  };

  const register = async (email: string, fullName: string, password: string) => {
    const response = await api.register(email, fullName, password);
    
    if (response.data) {
      const userResponse = await api.getCurrentUser();
      if (userResponse.data) {
        setUser(userResponse.data);
        return { success: true };
      }
    }

    return { success: false, error: response.error || 'Registration failed' };
  };

  const logout = () => {
    api.logout();
    setUser(null);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        login,
        register,
        logout,
        isAuthenticated: !!user,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}
