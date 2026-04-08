from typing import Protocol


class RepositorioProducto(Protocol):

  def leer_productos(self):
    ...

  def obtener_producto(self, idproducto: int):
    ...

  def crear_producto(self, producto: str, marca: str, precio):
    ...

  def actualizar_producto(self, idproducto: int, producto: str, marca: str, precio):
    ...

  def eliminar_producto(self, idproducto: int):
    ...


class RepositorioImagenProducto(Protocol):

  def leer_imagenes(self):
    ...

  def obtener_imagen(self, imagen_id: str):
    ...

  def crear_imagen(self, producto: str, descripcion: str, url: str):
    ...

  def actualizar_imagen(self, imagen_id: str, producto: str, descripcion: str, url: str):
    ...

  def eliminar_imagen(self, imagen_id: str):
    ...
