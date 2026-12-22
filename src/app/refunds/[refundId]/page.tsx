import { FileSearch } from "lucide-react";
import { EmptyState } from "@/components/empty-state";

export const metadata = { title: "Refund Detail · Refunds Admin" };

export default async function RefundDetailPage({
  params,
}: {
  params: Promise<{ refundId: string }>;
}) {
  const { refundId } = await params;

  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-foreground text-xl font-semibold">
          Refund {refundId}
        </h1>
        <p className="text-muted-foreground mt-1 text-sm">
          Status and audit history for this refund.
        </p>
      </div>
      <EmptyState
        icon={FileSearch}
        title="This screen is being built"
        description="The refund status and audit trail land in a follow-up task. This page is wired into navigation now so the app shell can be reviewed on its own."
      />
    </div>
  );
}
