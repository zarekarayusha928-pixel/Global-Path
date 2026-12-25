import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useState,
  type ReactNode,
} from 'react';
import {
  fetchCurrentSession,
  loginStudent,
  logoutStudent,
  registerStudent,
  type LoginPayload,
  type RegisterPayload,
  type UserSummary,
} from '../services/authApi';

interface AuthContextValue {
  user: UserSummary | null;
  isLoading: boolean;
  signIn: (payload: LoginPayload) => Promise<UserSummary>;
  signUp: (payload: RegisterPayload) => Promise<UserSummary>;
  signOut: () => Promise<void>;
  refreshSession: () => Promise<UserSummary | null>;
}

const AuthContext = createContext<AuthContextValue | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserSummary | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  const refreshSession = useCallback(async (): Promise<UserSummary | null> => {
    try {
      const session = await fetchCurrentSession();
      setUser(session.user);
      return session.user;
    } catch {
      setUser(null);
      return null;
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    void refreshSession();
  }, [refreshSession]);

  const signIn = useCallback(async (payload: LoginPayload): Promise<UserSummary> => {
    const session = await loginStudent(payload);
    setUser(session.user);
    return session.user;
  }, []);

  const signUp = useCallback(async (payload: RegisterPayload): Promise<UserSummary> => {
    const session = await registerStudent(payload);
    setUser(session.user);
    return session.user;
  }, []);

  const signOut = useCallback(async (): Promise<void> => {
    try {
      await logoutStudent();
    } finally {
      setUser(null);
    }
  }, []);

  return (
    <AuthContext.Provider value={{ user, isLoading, signIn, signUp, signOut, refreshSession }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error('useAuth must be used inside AuthProvider.');
  }
  return ctx;
}
