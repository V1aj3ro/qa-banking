from logging import Logger

import grpc
from tests.clients.grpc.interceptors.context_interceptor import GRPCTestContextInterceptor
from tests.clients.grpc.interceptors.logger_interceptor import GRPCLoggerInterceptor
from tests.config import get_test_settings


def build_gateway_grpc_test_client(logger: Logger) -> grpc.Channel:
    settings = get_test_settings()
    channel = grpc.insecure_channel(settings.gateway_grpc_client.client_url)

    return grpc.intercept_channel(
        channel,
        GRPCTestContextInterceptor(),
        GRPCLoggerInterceptor(logger=logger),
    )
