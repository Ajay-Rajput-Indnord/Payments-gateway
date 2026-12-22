import { Send } from "lucide-react";
import { EmptyState } from "@/components/empty-state";

export const metadata = { title: "Raise Refund · Refunds Admin" };

export default function RaiseRefundPage() {
  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-foreground text-xl font-semibold">Raise Refund</h1>
        <p className="text-muted-foreground mt-1 text-sm">
          Submit a refund request against a capture.
        </p>
      </div>
      <EmptyState
        icon={Send}
        title="This screen is being built"
        description="The capture lookup and refund request form land in a follow-up task. This page is wired into navigation now so the app shell can be reviewed on its own."
      />
    </div>
  );
}
