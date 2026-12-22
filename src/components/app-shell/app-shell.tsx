"use client";

import { useState, type ReactNode } from "react";
import Link from "next/link";
import { Landmark, Menu } from "lucide-react";
import { Button } from "@/components/ui/button";
import { ScrollArea } from "@/components/ui/scroll-area";
import {
  Sheet,
  SheetContent,
  SheetHeader,
  SheetTitle,
} from "@/components/ui/sheet";
import { SidebarNav } from "@/components/app-shell/sidebar-nav";
import { RoleSwitcher } from "@/components/app-shell/role-switcher";
import { useRole } from "@/lib/role";

// App-wide shell: header (product name, role switcher) plus a desktop sidebar
// and a mobile sheet, both sharing the same role-aware nav config.
export function AppShell({ children }: { children: ReactNode }) {
  const { role } = useRole();
  const [mobileNavOpen, setMobileNavOpen] = useState(false);

  return (
    <div className="flex min-h-screen flex-col">
      <header className="border-border bg-background/95 supports-backdrop-filter:bg-background/80 sticky top-0 z-40 flex h-14 shrink-0 items-center gap-3 border-b px-4 backdrop-blur sm:px-6">
        <Button
          variant="ghost"
          size="sm"
          className="md:hidden"
          onClick={() => setMobileNavOpen(true)}
        >
          <Menu data-icon="inline-start" />
          Menu
        </Button>
        <Link href="/" className="flex items-center gap-2 font-semibold">
          <Landmark className="text-primary size-5" aria-hidden="true" />
          <span>Refunds Admin</span>
        </Link>
        <div className="ml-auto flex items-center gap-2">
          <RoleSwitcher />
        </div>
      </header>

      <div className="flex flex-1">
        <aside className="border-border sticky top-14 hidden h-[calc(100vh-3.5rem)] w-60 shrink-0 border-r md:block">
          <ScrollArea className="h-full px-3 py-4">
            <SidebarNav role={role} />
          </ScrollArea>
        </aside>

        <main className="min-w-0 flex-1 px-4 py-6 sm:px-6 lg:px-8">
          <div className="mx-auto w-full max-w-5xl">{children}</div>
        </main>
      </div>

      <Sheet open={mobileNavOpen} onOpenChange={setMobileNavOpen}>
        <SheetContent side="left" className="w-72 p-0">
          <SheetHeader className="border-border border-b">
            <SheetTitle>Navigation</SheetTitle>
          </SheetHeader>
          <div className="px-3 py-4">
            <SidebarNav
              role={role}
              onNavigate={() => setMobileNavOpen(false)}
            />
          </div>
        </SheetContent>
      </Sheet>
    </div>
  );
}
