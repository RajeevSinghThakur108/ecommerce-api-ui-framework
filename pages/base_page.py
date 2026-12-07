class BasePage:
    """Base Page Object containing reusable Playwright UI helper methods."""

    def __init__(self, page):
        """Initialize with Playwright Page object."""
        pass

    def navigate(self, url: str):
        """Navigate to the given URL."""
        pass

    def click(self, locator: str):
        """Click an element using Playwright locator."""
        pass

    def fill(self, locator: str, text: str):
        """Fill text into an input field."""
        pass

    def get_text(self, locator: str) -> str:
        """Return visible text of an element."""
        pass

    def is_visible(self, locator: str) -> bool:
        """Check whether an element is visible."""
        pass

    def take_screenshot(self, path: str):
        """Capture and save a screenshot."""
        pass
