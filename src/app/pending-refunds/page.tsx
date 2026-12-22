import { FileClock } from "lucide-react";
import { EmptyState } from "@/components/empty-state";

export const metadata = { title: "Pending Refunds · Refunds Admin" };

export default function PendingRefundsPage() {
  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-foreground text-xl font-semibold">
          Pending Refunds
        </h1>
        <p className="text-muted-foreground mt-1 text-sm">
          Refunds awaiting a decision, oldest first.
        </p>
      </div>
      <EmptyState
        icon={FileClock}
        title="This screen is being built"
        description="The approval queue lands in a follow-up task. This page is wired into navigation now so the app shell can be reviewed on its own."
      />
    </div>
  );
}
