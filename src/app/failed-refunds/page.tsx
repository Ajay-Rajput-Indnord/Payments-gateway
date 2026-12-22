import { FileWarning } from "lucide-react";
import { EmptyState } from "@/components/empty-state";

export const metadata = { title: "Failed Refunds · Refunds Admin" };

export default function FailedRefundsPage() {
  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-foreground text-xl font-semibold">
          Failed Refunds
        </h1>
        <p className="text-muted-foreground mt-1 text-sm">
          Failed refunds, oldest first, with retry eligibility.
        </p>
      </div>
      <EmptyState
        icon={FileWarning}
        title="This screen is being built"
        description="The failed-refunds list lands in a follow-up task. This page is wired into navigation now so the app shell can be reviewed on its own."
      />
    </div>
  );
}
