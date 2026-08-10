import random

from playwright.sync_api import sync_playwright


# Number of simulated visitors.
NUMBER_OF_VISITORS = 50

# Address of the React frontend.
APP_URL = "http://localhost:5173"


def run_simulation() -> None:
    with sync_playwright() as playwright:
        # Use headless=False first so you can watch the simulation.
        browser = playwright.chromium.launch(headless=False)

        for visitor_number in range(NUMBER_OF_VISITORS):
            # Each context has separate cookies and localStorage.
            # This makes every context behave like a new visitor.
            context = browser.new_context()
            page = context.new_page()

            try:
                # Open the Smart Waiter frontend.
                page.goto(APP_URL)

                # Wait until the page finishes loading network requests.
                page.wait_for_load_state("networkidle")

                # 75% of visitors will add at least one item.
                will_order = random.random() < 0.75

                if will_order:
                    # Decide how many times this visitor clicks Add.
                    number_of_clicks = random.randint(1, 5)

                    for _ in range(number_of_clicks):
                        # Find add buttons used by either variant.
                        add_buttons = page.get_by_role(
                            "button",
                            name="Add to Order",
                            exact=True,
                        ).or_(
                            page.get_by_role(
                                "button",
                                name="+ Add",
                                exact=True,
                            )
                        )

                        if add_buttons.count() > 0:
                            button_index = random.randrange(
                                add_buttons.count()
                            )

                            add_buttons.nth(button_index).click()

                            # Give React time to update the order.
                            page.wait_for_timeout(
                                random.randint(200, 800)
                            )

                    # 80% of visitors who added something complete the order.
                    will_complete = random.random() < 0.80

                    if will_complete:
                        try:
                            complete_button = page.get_by_role(
                                "button",
                                name="Complete Order",
                                exact=True,
                            )

                            # Wait until React displays the button.
                            complete_button.wait_for(
                                state="visible",
                                timeout=5000,
                            )

                            # Click and wait for the completion event request.
                            with page.expect_response(
                                lambda response:
                                    "/experiments/events" in response.url
                                    and response.request.method == "POST",
                                timeout=5000,
                            ):
                                complete_button.click()

                            print(
                                f"Visitor {visitor_number + 1} "
                                f"completed the order"
                            )

                        except Exception as error:
                            print(
                                f"Visitor {visitor_number + 1} "
                                f"could not complete: {error}"
                            )

                # Give any remaining requests time to finish.
                page.wait_for_timeout(500)

            finally:
                # Always close this visitor's browser session.
                context.close()

            print(
                f"Completed visitor "
                f"{visitor_number + 1}/{NUMBER_OF_VISITORS}"
            )

        browser.close()


if __name__ == "__main__":
    run_simulation()