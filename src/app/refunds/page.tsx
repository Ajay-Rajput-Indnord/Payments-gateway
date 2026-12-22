import { FileSearch } from "lucide-react";
import { EmptyState } from "@/components/empty-state";

export const metadata = { title: "Refund Detail · Refunds Admin" };

export default function RefundsIndexPage() {
  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-foreground text-xl font-semibold">Refund Detail</h1>
        <p className="text-muted-foreground mt-1 text-sm">
          A refund&apos;s status and audit history.
        </p>
      </div>
      <EmptyState
        icon={FileSearch}
        title="No refund selected"
        description="Open a refund from the Raise Refund result, the Pending Refunds queue or the Failed Refunds list to see its detail and audit history here."
      />
    </div>
  );
}
