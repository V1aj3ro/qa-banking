from typing import Awaitable, Callable

from grpc import HandlerCallDetails, RpcMethodHandler
from grpc.aio import (
    ClientCallDetails,
    ServerInterceptor,
    UnaryUnaryClientInterceptor,
)
from grpc.aio._call import UnaryUnaryCall
from grpc.aio._typing import RequestType, ResponseType

from libs.context.base import (
    TEST_SCENARIO_HEADER,
    RequestContext,
    build_grpc_metadata,
    reset_request_context,
    set_request_context,
)


def _wrap_unary_unary(behavior, context: RequestContext):
    async def wrapper(request, servicer_context):
        token = set_request_context(context)
        try:
            return await behavior(request, servicer_context)
        finally:
            reset_request_context(token)

    return wrapper


def _wrap_unary_stream(behavior, context: RequestContext):
    async def wrapper(request, servicer_context):
        token = set_request_context(context)
        try:
            async for response in behavior(request, servicer_context):
                yield response
        finally:
            reset_request_context(token)

    return wrapper


def _wrap_stream_unary(behavior, context: RequestContext):
    async def wrapper(request_iterator, servicer_context):
        token = set_request_context(context)
        try:
            return await behavior(request_iterator, servicer_context)
        finally:
            reset_request_context(token)

    return wrapper


def _wrap_stream_stream(behavior, context: RequestContext):
    async def wrapper(request_iterator, servicer_context):
        token = set_request_context(context)
        try:
            async for response in behavior(request_iterator, servicer_context):
                yield response
        finally:
            reset_request_context(token)

    return wrapper


class GRPCRequestContextInterceptor(ServerInterceptor):
    """Read ``x-test-scenario`` from incoming metadata into the context."""

    async def intercept_service(
            self,
            continuation: Callable[[HandlerCallDetails], Awaitable[RpcMethodHandler]],
            handler_call_details: HandlerCallDetails,
    ) -> RpcMethodHandler:
        handler = await continuation(handler_call_details)
        if handler is None:
            return handler

        metadata = dict(handler_call_details.invocation_metadata or ())
        context = RequestContext(test_scenario=metadata.get(TEST_SCENARIO_HEADER))
        if not context.test_scenario:
            return handler

        replacements = {}
        if handler.unary_unary is not None:
            replacements["unary_unary"] = _wrap_unary_unary(handler.unary_unary, context)
        if handler.unary_stream is not None:
            replacements["unary_stream"] = _wrap_unary_stream(handler.unary_stream, context)
        if handler.stream_unary is not None:
            replacements["stream_unary"] = _wrap_stream_unary(handler.stream_unary, context)
        if handler.stream_stream is not None:
            replacements["stream_stream"] = _wrap_stream_stream(handler.stream_stream, context)

        return handler._replace(**replacements) if replacements else handler


class GRPCRequestContextClientInterceptor(UnaryUnaryClientInterceptor):
    """Forward the current test scenario to downstream gRPC services."""

    async def intercept_unary_unary(
            self,
            continuation: Callable[[ClientCallDetails, RequestType], UnaryUnaryCall],
            client_call_details: ClientCallDetails,
            request: RequestType,
    ) -> UnaryUnaryCall | ResponseType:
        metadata = tuple(client_call_details.metadata or ()) + build_grpc_metadata()
        if metadata:
            client_call_details = client_call_details._replace(metadata=metadata)

        return await continuation(client_call_details, request)
