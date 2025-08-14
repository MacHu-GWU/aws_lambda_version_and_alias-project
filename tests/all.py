# -*- coding: utf-8 -*-

if __name__ == "__main__":
    from aws_lambda_version_and_alias.tests import run_cov_test

    run_cov_test(
        __file__,
        "aws_lambda_version_and_alias",
        is_folder=True,
        preview=False,
    )
