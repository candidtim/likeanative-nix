from unittest.mock import MagicMock, patch

from likeanative.corrector import Corrector


def test_correct_text_nominal():
    """Smoke test for a Corrector."""

    mock_response = MagicMock()
    mock_response.choices[0].message.content = "foo bar"

    with patch("likeanative.corrector.OpenAI") as mock_openai:
        mock_openai.return_value.chat.completions.create.return_value = mock_response

        corrector = Corrector("Navaho", "test-key", "https://test.api", "test-model")
        result = corrector.correct_text("baz qux")

    mock_openai.assert_called_once_with(api_key="test-key", base_url="https://test.api")
    assert result == "foo bar"
