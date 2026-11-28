from starlette.datastructures import Headers
from starlette.types import ASGIApp, Receive, Scope, Send

from libs.context.base import (
    TEST_SCENARIO_HEADER,
    RequestContext,
    reset_request_context,
    set_request_context,
)


class RequestContextMiddleware:
    """Populate the request context from incoming HTTP headers.

    The middleware is intentionally implemented as a raw ASGI middleware so
    the context variable is set in the same task that handles the request and
    is therefore visible to all downstream client calls.
    """

    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        headers = Headers(scope=scope)
        token = set_request_context(
            RequestContext(test_scenario=headers.get(TEST_SCENARIO_HEADER))
        )

        try:
            await self.app(scope, receive, send)
        finally:
            reset_request_context(token)
