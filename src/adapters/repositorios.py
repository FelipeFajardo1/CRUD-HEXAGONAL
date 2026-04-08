from src.config.mongo_connection import get_mongo_connection
from src.config.mysql_connection import get_mysql_connection

from bson import ObjectId


class ProductoMysql:

  @staticmethod
  def leer_productos():
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute("SELECT idproducto, producto, marca, precio FROM producto")
        return cursor.fetchall()
    finally:
      connection.close()


  @staticmethod
  def obtener_producto(idproducto: int):
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute(
          "SELECT idproducto, producto, marca, precio FROM producto WHERE idproducto = %s",
          (idproducto,),
        )
        return cursor.fetchone()
    finally:
      connection.close()


  @staticmethod
  def crear_producto(producto: str, marca: str, precio):
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute(
          "SELECT COUNT(*) AS c FROM producto WHERE producto = %s AND marca = %s",
          (producto, marca),
        )
        if (cursor.fetchone() or {}).get("c", 0) > 0:
          raise ValueError("Ya existe un producto con el mismo nombre y marca")

        cursor.execute(
          "INSERT INTO producto (producto, marca, precio) VALUES (%s, %s, %s)",
          (producto, marca, precio),
        )
        connection.commit()
        return cursor.lastrowid
    finally:
      connection.close()


  @staticmethod
  def actualizar_producto(idproducto: int, producto: str, marca: str, precio):
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute(
          """
          SELECT COUNT(*) AS c
          FROM producto
          WHERE producto = %s AND marca = %s AND idproducto <> %s
          """,
          (producto, marca, idproducto),
        )
        if (cursor.fetchone() or {}).get("c", 0) > 0:
          raise ValueError("Ya existe otro producto con el mismo nombre y marca")

        cursor.execute(
          "UPDATE producto SET producto = %s, marca = %s, precio = %s WHERE idproducto = %s",
          (producto, marca, precio, idproducto),
        )
        connection.commit()
        return cursor.rowcount > 0
    finally:
      connection.close()


  @staticmethod
  def eliminar_producto(idproducto: int):
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute("DELETE FROM producto WHERE idproducto = %s", (idproducto,))
        connection.commit()
        return cursor.rowcount > 0
    finally:
      connection.close()


class ImagenProductoMongo:

  @staticmethod
  def leer_imagenes():
    db = get_mongo_connection()
    imagenes = list(db.producto.find({}, {"producto": 1, "descripcion": 1, "url": 1}))
    for imagen in imagenes:
      imagen["_id"] = str(imagen["_id"])
    return imagenes


  @staticmethod
  def obtener_imagen(imagen_id: str):
    db = get_mongo_connection()
    try:
      oid = ObjectId(imagen_id)
    except Exception:
      return None

    imagen = db.producto.find_one(
      {"_id": oid}, {"producto": 1, "descripcion": 1, "url": 1}
    )
    if not imagen:
      return None

    imagen["_id"] = str(imagen["_id"])
    return imagen


  @staticmethod
  def crear_imagen(producto: str, descripcion: str, url: str):
    db = get_mongo_connection()
    existente = db.producto.find_one({"url": url}, {"_id": 1})
    if existente:
      raise ValueError("Ya existe una imagen con esa URL")

    result = db.producto.insert_one(
      {"producto": producto, "descripcion": descripcion, "url": url}
    )
    return str(result.inserted_id)


  @staticmethod
  def actualizar_imagen(imagen_id: str, producto: str, descripcion: str, url: str):
    db = get_mongo_connection()
    try:
      oid = ObjectId(imagen_id)
    except Exception:
      return False

    existente = db.producto.find_one({"url": url}, {"_id": 1})
    if existente and str(existente.get("_id")) != str(oid):
      raise ValueError("Ya existe otra imagen con esa URL")

    result = db.producto.update_one(
      {"_id": oid},
      {"$set": {"producto": producto, "descripcion": descripcion, "url": url}},
    )
    return result.matched_count > 0


  @staticmethod
  def eliminar_imagen(imagen_id: str):
    db = get_mongo_connection()
    try:
      oid = ObjectId(imagen_id)
    except Exception:
      return False

    result = db.producto.delete_one({"_id": oid})
    return result.deleted_count > 0
