from typing import Callable

from grpc import ClientCallDetails, UnaryUnaryClientInterceptor

from tests.context.base import build_grpc_test_metadata


class GRPCTestContextInterceptor(UnaryUnaryClientInterceptor):
    """Attach the current test scenario to every gRPC call."""

    def intercept_unary_unary(
            self,
            continuation: Callable,
            client_call_details: ClientCallDetails,
            request,
    ):
        metadata = tuple(client_call_details.metadata or ()) + build_grpc_test_metadata()
        if metadata:
            client_call_details = client_call_details._replace(metadata=metadata)

        return continuation(client_call_details, request)
