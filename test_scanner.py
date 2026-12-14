
import unittest
import socket
import errno

from unittest.mock import patch, call
from scanner import scan_port, scan_range


class TestScanner(unittest.TestCase):

    def setUp(self):
        self.host = "127.0.0.1"
        self.port = 8080
        self.timeout = 1.0

    # Test 1: Open port
    @patch("scanner.socket.socket")
    def test_open_port(self, mock_socket):
        mock_sock = mock_socket.return_value.__enter__.return_value
        mock_sock.connect.return_value = None

        result = scan_port(self.host, self.port, self.timeout)

        self.assertEqual(result, (8080, "OPEN"))
        mock_sock.settimeout.assert_called_once_with(self.timeout)
        mock_sock.connect.assert_called_once_with(
            (self.host, self.port)
        )

    # Test 2: Closed port
    @patch("scanner.socket.socket")
    def test_closed_port(self, mock_socket):
        mock_sock = mock_socket.return_value.__enter__.return_value
        mock_sock.connect.side_effect = ConnectionRefusedError()

        result = scan_port(self.host, self.port, self.timeout)

        self.assertEqual(result, (8080, "CLOSED"))

    # Test 3: Connection timeout
    @patch("scanner.socket.socket")
    def test_timeout(self, mock_socket):
        mock_sock = mock_socket.return_value.__enter__.return_value
        mock_sock.connect.side_effect = socket.timeout()

        result = scan_port(self.host, self.port, self.timeout)

        self.assertEqual(result, (8080, "TIMEOUT"))

    # Test 4: Unreachable host
    @patch("scanner.socket.socket")
    def test_unreachable_host(self, mock_socket):
        mock_sock = mock_socket.return_value.__enter__.return_value
        mock_sock.connect.side_effect = OSError(
            errno.EHOSTUNREACH,
            "Host unreachable"
        )

        result = scan_port(self.host, self.port, self.timeout)

        self.assertEqual(result, (8080, "UNREACHABLE"))

    # Test 5: Invalid hostname
    @patch("scanner.socket.socket")
    def test_invalid_hostname(self, mock_socket):
        mock_sock = mock_socket.return_value.__enter__.return_value
        mock_sock.connect.side_effect = socket.gaierror()

        result = scan_port(
            "invalid.host", self.port, self.timeout
        )

        self.assertEqual(
            result,
            (8080, "ERROR - Invalid or unresolved hostname")
        )

    # Test 6: Unexpected socket error
    @patch("scanner.socket.socket")
    def test_unexpected_socket_error(self, mock_socket):
        mock_sock = mock_socket.return_value.__enter__.return_value
        mock_sock.connect.side_effect = OSError(
            "Unexpected socket error"
        )

        result = scan_port(self.host, self.port, self.timeout)

        self.assertEqual(
            result,
            (8080, "ERROR - Unexpected socket error")
        )

    # Test 7: Concurrent port range scanning
    @patch("scanner.scan_port")
    def test_port_range(self, mock_scan_port):
        mock_scan_port.side_effect = (
            lambda host, port, timeout: (port, "CLOSED")
        )

        results = scan_range(
            self.host, 8000, 8004, 5, self.timeout
        )

        expected = [
            (8000, "CLOSED"),
            (8001, "CLOSED"),
            (8002, "CLOSED"),
            (8003, "CLOSED"),
            (8004, "CLOSED")
        ]

        self.assertEqual(len(results), 5)
        self.assertCountEqual(results, expected)
        self.assertEqual(mock_scan_port.call_count, 5)

        mock_scan_port.assert_has_calls(
            [
                call(self.host, port, self.timeout)
                for port in range(8000, 8005)
            ],
            any_order=True
        )


if __name__ == "__main__":
    unittest.main()
