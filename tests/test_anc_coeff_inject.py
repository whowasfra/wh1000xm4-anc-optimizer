"""Tests for the persistent ANC coefficient injection tool."""

from __future__ import annotations

import pytest

from tools.anc_coeff_inject import has_atci_error, parse_words


class TestWordParsing:
    def test_hex_and_decimal(self) -> None:
        words = parse_words(",".join(["0x10000000"] + ["0"] * 9))
        assert len(words) == 10
        assert words[0] == 0x10000000
        assert words[5] == 0

    def test_wrong_count_rejected(self) -> None:
        with pytest.raises(ValueError):
            parse_words("0x10000000,0")


class TestAtciErrorDetection:
    def test_empty_response_is_error(self) -> None:
        assert has_atci_error([("AT+NCOPTTOOL=NCOPTSET,0,0x10000000", "")])

    def test_hex_encoded_error_detected(self) -> None:
        err_hex = b"\r\nERROR\r\n".hex()
        assert has_atci_error([("AT+NCOPTTOOL=NCOPTSET,0,0x10000000", err_hex)])

    def test_non_error_hex_accepted(self) -> None:
        assert not has_atci_error([("AT+NCOPTTOOL=NCOPTSET,0,0x10000000", "000054")])
