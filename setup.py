from setuptools import setup, find_packages

setup(
    name="myproject",                # パッケージ名
    version="0.1.0",                 # バージョン
    packages=find_packages(),        # パッケージ自動検出
    install_requires=[               # 依存ライブラリ
        "django>=4.0",
        "requests",
    ],
)