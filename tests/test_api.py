# -*- coding: utf-8 -*-

from aws_lambda_version_and_alias import api


def test():
    _ = api


if __name__ == "__main__":
    from aws_lambda_version_and_alias.tests import run_cov_test

    run_cov_test(
        __file__,
        "aws_lambda_version_and_alias.api",
        preview=False,
    )
