"""Catalog endpoints."""

from __future__ import annotations

from flask import current_app, request
from flask_smorest import Blueprint, abort

from app.application.use_cases.catalog.list_products import ListProductsUseCase
from app.application.use_cases.catalog.get_product import GetProductUseCase
from app.application.use_cases.catalog.search_products import SearchProductsUseCase
from app.domain.exceptions import NotFoundError

bp = Blueprint(
    "catalog",
    __name__,
    url_prefix="/",
    description="Public catalog browsing endpoints",
)


@bp.get("/products")
@bp.response(200)  # no Pydantic schema here
def list_products():  # type: ignore[no-untyped-def]
    container = current_app.config["container"]

    # Basic pagination params
    try:
        page = int(request.args.get("page", 1))
        per_page = int(request.args.get("per_page", 20))
        if page < 1 or per_page < 1:
            raise ValueError
    except ValueError:
        abort(400, message="Invalid pagination parameters")

    skip = (page - 1) * per_page
    usecase = ListProductsUseCase(container.product_repository)
    products = usecase.execute(skip=skip, limit=per_page)

    return {
        "page": page,
        "per_page": per_page,
        "items": [p.model_dump() for p in products],
        # if you later add total count, include it here
    }


@bp.get("/products/<string:slug>")
@bp.response(200)  # no Pydantic schema here
def get_product(slug: str):  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    usecase = GetProductUseCase(container.product_repository)
    try:
        product = usecase.execute(slug)
        return product.model_dump()
    except NotFoundError as exc:
        abort(404, message=str(exc))


@bp.get("/search")
@bp.response(200)  # no Pydantic schema here
def search_products():  # type: ignore[no-untyped-def]
    container = current_app.config["container"]

    q = request.args.get("q", "") or ""
    try:
        limit = int(request.args.get("limit", 20))
        if limit < 1:
            raise ValueError
    except ValueError:
        abort(400, message="Invalid 'limit' parameter")

    usecase = SearchProductsUseCase(container.product_repository)
    products = usecase.execute(q=q, limit=limit)
    return {"query": q, "items": [p.model_dump() for p in products]}
