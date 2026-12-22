import type { LucideIcon } from "lucide-react";
import { FileClock, FileSearch, FileWarning, Send } from "lucide-react";
import type { Role } from "@/lib/role";

export type NavItem = {
  label: string;
  href: string;
  icon: LucideIcon;
  roles: Role[];
  description: string;
};

// Single source of truth for the app shell's primary navigation, shared by the
// desktop sidebar and the mobile sheet. "roles" controls which nav items a
// given dev-role sees per the role-aware navigation requirement.
export const NAV_ITEMS: NavItem[] = [
  {
    label: "Raise Refund",
    href: "/raise-refund",
    icon: Send,
    roles: ["support_agent"],
    description: "Submit a refund request against a capture",
  },
  {
    label: "Pending Refunds",
    href: "/pending-refunds",
    icon: FileClock,
    roles: ["finance_approver"],
    description: "Approve or reject refunds awaiting a decision",
  },
  {
    label: "Failed Refunds",
    href: "/failed-refunds",
    icon: FileWarning,
    roles: ["finance_approver"],
    description: "Find a failed refund to retry",
  },
  {
    label: "Refund Detail",
    href: "/refunds",
    icon: FileSearch,
    roles: ["support_agent", "finance_approver"],
    description: "Look up a refund's status and audit history",
  },
];
