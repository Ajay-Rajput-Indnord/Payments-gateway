"use client";

import { ChevronDown, UserCog } from "lucide-react";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuGroup,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { Button } from "@/components/ui/button";
import { ROLES, useRole } from "@/lib/role";

// Dev-only "viewing as" switcher standing in for sign-in: lets the current
// role be changed at runtime so role-aware navigation can be exercised
// without a real auth system. Clearly labelled so it isn't mistaken for a
// finished account menu.
export function RoleSwitcher() {
  const { role, setRole } = useRole();
  const current = ROLES.find((r) => r.value === role);

  return (
    <DropdownMenu>
      <DropdownMenuTrigger
        render={
          <Button variant="outline" size="sm">
            <UserCog data-icon="inline-start" />
            {current?.label}
            <ChevronDown data-icon="inline-end" className="opacity-60" />
          </Button>
        }
      />
      <DropdownMenuContent align="end">
        <DropdownMenuGroup>
          <DropdownMenuLabel>Viewing as (dev only)</DropdownMenuLabel>
          <DropdownMenuSeparator />
          {ROLES.map((r) => (
            <DropdownMenuItem key={r.value} onClick={() => setRole(r.value)}>
              {r.label}
            </DropdownMenuItem>
          ))}
        </DropdownMenuGroup>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}
