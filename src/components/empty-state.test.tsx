import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { Send } from "lucide-react";
import { EmptyState } from "@/components/empty-state";

describe("EmptyState", () => {
  it("renders the title and description, never bare text alone", () => {
    render(
      <EmptyState
        icon={Send}
        title="Nothing here yet"
        description="Come back once there is something to show."
      />,
    );

    expect(
      screen.getByRole("heading", { name: "Nothing here yet" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Come back once there is something to show."),
    ).toBeInTheDocument();
  });
});
