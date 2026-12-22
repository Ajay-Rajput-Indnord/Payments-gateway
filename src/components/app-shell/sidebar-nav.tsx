import { NAV_ITEMS } from "@/lib/nav";
import type { Role } from "@/lib/role";
import { NavLink } from "@/components/app-shell/nav-link";

// Filters the shared nav config down to what the active dev-role can see.
export function SidebarNav({
  role,
  onNavigate,
}: {
  role: Role;
  onNavigate?: () => void;
}) {
  const items = NAV_ITEMS.filter((item) => item.roles.includes(role));

  return (
    <nav aria-label="Primary" className="flex flex-col gap-1">
      {items.map((item) => (
        <NavLink key={item.href} item={item} onNavigate={onNavigate} />
      ))}
    </nav>
  );
}
