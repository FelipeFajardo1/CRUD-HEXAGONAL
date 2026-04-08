from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


def listar_productos(repositorio: RepositorioProducto):
  return repositorio.leer_productos()


def obtener_producto(repositorio: RepositorioProducto, idproducto: int):
  return repositorio.obtener_producto(idproducto)


def crear_producto(
  repositorio: RepositorioProducto, producto: str, marca: str, precio
):
  return repositorio.crear_producto(producto, marca, precio)


def actualizar_producto(
  repositorio: RepositorioProducto,
  idproducto: int,
  producto: str,
  marca: str,
  precio,
):
  return repositorio.actualizar_producto(idproducto, producto, marca, precio)


def eliminar_producto(repositorio: RepositorioProducto, idproducto: int):
  return repositorio.eliminar_producto(idproducto)


def listar_imagenes(repositorio: RepositorioImagenProducto):
  return repositorio.leer_imagenes()


def obtener_imagen(repositorio: RepositorioImagenProducto, imagen_id: str):
  return repositorio.obtener_imagen(imagen_id)


def crear_imagen(
  repositorio: RepositorioImagenProducto,
  producto: str,
  descripcion: str,
  url: str,
):
  return repositorio.crear_imagen(producto, descripcion, url)


def actualizar_imagen(
  repositorio: RepositorioImagenProducto,
  imagen_id: str,
  producto: str,
  descripcion: str,
  url: str,
):
  return repositorio.actualizar_imagen(imagen_id, producto, descripcion, url)


def eliminar_imagen(repositorio: RepositorioImagenProducto, imagen_id: str):
  return repositorio.eliminar_imagen(imagen_id)
