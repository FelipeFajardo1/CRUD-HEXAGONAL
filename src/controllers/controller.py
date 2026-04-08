from decimal import Decimal, InvalidOperation
from urllib.parse import urlparse

from flask import Blueprint, redirect, render_template, request, url_for

from src.application.casos_uso import (
  actualizar_imagen,
  actualizar_producto,
  crear_imagen,
  crear_producto,
  eliminar_imagen,
  eliminar_producto,
  listar_imagenes,
  listar_productos,
  obtener_imagen,
  obtener_producto,
)
from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


def _parse_precio(precio_raw: str):
  value = (precio_raw or "").strip()
  if not value:
    raise ValueError("El precio es obligatorio")

  value = value.replace(",", ".")
  try:
    precio = Decimal(value)
  except InvalidOperation as exc:
    raise ValueError("El precio debe ser numérico") from exc

  if precio < 0:
    raise ValueError("El precio no puede ser negativo")

  return precio


def _validar_url(url: str):
  value = (url or "").strip()
  if not value:
    raise ValueError("La URL es obligatoria")

  parsed = urlparse(value)
  if parsed.scheme not in {"http", "https"} or not parsed.netloc:
    raise ValueError("La URL debe ser válida (http/https)")

  return value


def crear_blueprint_productos(
  repositorio_producto: RepositorioProducto,
  repositorio_imagen: RepositorioImagenProducto,
):
  productos_c = Blueprint(
    'productos_c', __name__, template_folder='../templates'
  )

  @productos_c.route("/productos")
  def obtener_productos():
    data = listar_productos(repositorio_producto)
    return render_template("productos.html", data=data)


  @productos_c.route("/productos/nuevo", methods=["GET", "POST"])
  def crear_producto_view():
    if request.method == "POST":
      producto = request.form.get("producto", "").strip()
      marca = request.form.get("marca", "").strip()
      precio_raw = request.form.get("precio", "").strip()

      try:
        if not producto:
          raise ValueError("El nombre del producto es obligatorio")
        if not marca:
          raise ValueError("La marca es obligatoria")
        precio = _parse_precio(precio_raw)

        crear_producto(repositorio_producto, producto, marca, precio)
        return redirect(url_for("productos_c.obtener_productos"))
      except ValueError as exc:
        return (
          render_template(
            "producto_form.html",
            modo="crear",
            error=str(exc),
            producto_data={"producto": producto, "marca": marca, "precio": precio_raw},
          ),
          400,
        )

    return render_template(
      "producto_form.html",
      modo="crear",
      producto_data={"producto": "", "marca": "", "precio": ""},
    )


  @productos_c.route("/productos/<int:idproducto>/editar", methods=["GET", "POST"])
  def editar_producto_view(idproducto: int):
    if request.method == "POST":
      producto = request.form.get("producto", "").strip()
      marca = request.form.get("marca", "").strip()
      precio_raw = request.form.get("precio", "").strip()

      try:
        if not producto:
          raise ValueError("El nombre del producto es obligatorio")
        if not marca:
          raise ValueError("La marca es obligatoria")
        precio = _parse_precio(precio_raw)

        actualizar_producto(repositorio_producto, idproducto, producto, marca, precio)
        return redirect(url_for("productos_c.obtener_productos"))
      except ValueError as exc:
        return (
          render_template(
            "producto_form.html",
            modo="editar",
            error=str(exc),
            producto_data={
              "idproducto": idproducto,
              "producto": producto,
              "marca": marca,
              "precio": precio_raw,
            },
          ),
          400,
        )

    producto_data = obtener_producto(repositorio_producto, idproducto)
    if not producto_data:
      return "Producto no encontrado", 404

    return render_template(
      "producto_form.html",
      modo="editar",
      producto_data=producto_data,
    )


  @productos_c.route("/productos/<int:idproducto>/eliminar", methods=["POST"])
  def eliminar_producto_view(idproducto: int):
    eliminar_producto(repositorio_producto, idproducto)
    return redirect(url_for("productos_c.obtener_productos"))

  @productos_c.route("/imagenes_productos")
  def obtener_imagenes():
    data2 = listar_imagenes(repositorio_imagen)
    return render_template("imagenes_productos.html", data2=data2)


  @productos_c.route("/imagenes_productos/nueva", methods=["GET", "POST"])
  def crear_imagen_view():
    if request.method == "POST":
      producto = request.form.get("producto", "").strip()
      descripcion = request.form.get("descripcion", "").strip()
      url_raw = request.form.get("url", "").strip()

      try:
        if not producto:
          raise ValueError("El nombre del producto es obligatorio")
        if not descripcion:
          raise ValueError("La descripción es obligatoria")
        url = _validar_url(url_raw)

        crear_imagen(repositorio_imagen, producto, descripcion, url)
        return redirect(url_for("productos_c.obtener_imagenes"))
      except ValueError as exc:
        return (
          render_template(
            "imagen_form.html",
            modo="crear",
            error=str(exc),
            imagen_data={"producto": producto, "descripcion": descripcion, "url": url_raw},
          ),
          400,
        )

    return render_template(
      "imagen_form.html",
      modo="crear",
      imagen_data={"producto": "", "descripcion": "", "url": ""},
    )


  @productos_c.route("/imagenes_productos/<string:imagen_id>/editar", methods=["GET", "POST"])
  def editar_imagen_view(imagen_id: str):
    if request.method == "POST":
      producto = request.form.get("producto", "").strip()
      descripcion = request.form.get("descripcion", "").strip()
      url_raw = request.form.get("url", "").strip()

      try:
        if not producto:
          raise ValueError("El nombre del producto es obligatorio")
        if not descripcion:
          raise ValueError("La descripción es obligatoria")
        url = _validar_url(url_raw)

        actualizar_imagen(repositorio_imagen, imagen_id, producto, descripcion, url)
        return redirect(url_for("productos_c.obtener_imagenes"))
      except ValueError as exc:
        return (
          render_template(
            "imagen_form.html",
            modo="editar",
            error=str(exc),
            imagen_data={
              "_id": imagen_id,
              "producto": producto,
              "descripcion": descripcion,
              "url": url_raw,
            },
          ),
          400,
        )

    imagen_data = obtener_imagen(repositorio_imagen, imagen_id)
    if not imagen_data:
      return "Imagen no encontrada", 404

    return render_template(
      "imagen_form.html",
      modo="editar",
      imagen_data=imagen_data,
    )


  @productos_c.route("/imagenes_productos/<string:imagen_id>/eliminar", methods=["POST"])
  def eliminar_imagen_view(imagen_id: str):
    eliminar_imagen(repositorio_imagen, imagen_id)
    return redirect(url_for("productos_c.obtener_imagenes"))

  return productos_c






