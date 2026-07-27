from coreldraw_mcp.api.backend import Backend


def create_backend(kind: str = "mock") -> Backend:
    if kind == "mock":
        from coreldraw_mcp.backends.mock_backend import MockBackend
        return MockBackend()
    if kind == "com":
        from coreldraw_mcp.backends.com_backend import COMBackend
        return COMBackend()
    msg = f"Unknown backend kind: {kind}"
    raise ValueError(msg)