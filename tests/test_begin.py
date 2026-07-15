from unittest.mock import patch

from begin import main


def test_main_waits_for_enter_before_printing(capsys):
    with patch("builtins.input", return_value="") as mock_input:
        main()

    captured = capsys.readouterr()
    assert captured.out == "Hello, World!\n"
    mock_input.assert_called_once_with("Press Enter to continue...")


def test_main_accepts_non_empty_input_and_prints_after_action(capsys):
    with patch("builtins.input", return_value="anything typed") as mock_input:
        main()

    captured = capsys.readouterr()
    assert captured.out == "Hello, World!\n"
    mock_input.assert_called_once_with("Press Enter to continue...")


def test_main_does_not_print_when_input_is_interrupted(capsys):
    with patch("builtins.input", side_effect=KeyboardInterrupt):
        try:
            main()
        except KeyboardInterrupt:
            pass

    captured = capsys.readouterr()
    assert captured.out == ""
