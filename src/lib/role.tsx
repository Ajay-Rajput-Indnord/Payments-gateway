"use client";

import {
  createContext,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";

export type Role = "support_agent" | "finance_approver";

export const ROLES: { value: Role; label: string }[] = [
  { value: "support_agent", label: "Support agent" },
  { value: "finance_approver", label: "Finance approver" },
];

const STORAGE_KEY = "refunds-admin:dev-role";
const DEFAULT_ROLE: Role = "support_agent";

type RoleContextValue = {
  role: Role;
  setRole: (role: Role) => void;
};

const RoleContext = createContext<RoleContextValue | null>(null);

function isRole(value: string | null): value is Role {
  return value === "support_agent" || value === "finance_approver";
}

// Dev-only stand-in for real sign-in: holds the active role in context + localStorage
// so the app-shell nav can be role-aware before an auth system exists. Replace with a
// real session/identity lookup once auth is built.
export function RoleProvider({ children }: { children: ReactNode }) {
  const [role, setRoleState] = useState<Role>(DEFAULT_ROLE);

  useEffect(() => {
    const stored = window.localStorage.getItem(STORAGE_KEY);
    if (isRole(stored)) {
      setRoleState(stored);
    }
  }, []);

  const setRole = (next: Role) => {
    setRoleState(next);
    window.localStorage.setItem(STORAGE_KEY, next);
  };

  const value = useMemo(() => ({ role, setRole }), [role]);

  return <RoleContext.Provider value={value}>{children}</RoleContext.Provider>;
}

export function useRole() {
  const ctx = useContext(RoleContext);
  if (!ctx) {
    throw new Error("useRole must be used within a RoleProvider");
  }
  return ctx;
}
