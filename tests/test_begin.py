from begin import build_message, main


def test_build_message_returns_expected_text() -> None:
    assert build_message() == "Hello, World!"


def test_main_prints_expected_text(capsys) -> None:
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello, World!\n"
