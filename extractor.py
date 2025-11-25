import argparse
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def get_exif_data(image_path):
    """Extrae la data EXIF cruda de una imagen."""
    try:
        image = Image.open(image_path)
        image.verify() 
        image = Image.open(image_path)
        exif_data = image._getexif()
        return exif_data
    except Exception as e:
        print(f"❌ Error al abrir la imagen: {e}")
        return None

def get_labeled_exif(exif_data):
    """Convierte los IDs numéricos de los tags en nombres legibles."""
    labeled = {}
    if exif_data:
        for tag_id, value in exif_data.items():
            tag_name = TAGS.get(tag_id, tag_id)
            labeled[tag_name] = value
    return labeled

def get_geotagging(exif_data):
    """Extrae específicamente los datos de GPS si existen."""
    if not exif_data:
        return None

    geotagging = {}
    for (tag, value) in exif_data.items():
        decoded = TAGS.get(tag, tag)
        if decoded == 'GPSInfo':
            for t in value:
                sub_decoded = GPSTAGS.get(t, t)
                geotagging[sub_decoded] = value[t]
    return geotagging

def convert_to_degrees(value):
    """Convierte el formato GPS (Grados, Minutos, Segundos) a Grados Decimales."""
    try:
        d = float(value[0])
        m = float(value[1])
        s = float(value[2])
        return d + (m / 60.0) + (s / 3600.0)
    except:
        return 0.0

def get_lat_lon(geotags):
    """Obtiene latitud y longitud legibles de los geotags."""
    # 🛑 CORRECCIÓN AQUÍ: Si no hay geotags, devolvemos None, None para evitar el crash
    if not geotags:
        return None, None

    lat = None
    lon = None

    try:
        if 'GPSLatitude' in geotags and 'GPSLatitudeRef' in geotags:
            lat = convert_to_degrees(geotags['GPSLatitude'])
            if geotags['GPSLatitudeRef'] != 'N':
                lat = -lat

        if 'GPSLongitude' in geotags and 'GPSLongitudeRef' in geotags:
            lon = convert_to_degrees(geotags['GPSLongitude'])
            if geotags['GPSLongitudeRef'] != 'E':
                lon = -lon
    except Exception as e:
        print(f"⚠️ Error calculando coordenadas: {e}")
        return None, None

    return lat, lon

def print_report(path, labeled_exif, lat, lon):
    print("\n" + "="*50)
    print(f"🔍 REPORTE FORENSE: {path}")
    print("="*50)

    print("\n📱 DISPOSITIVO Y CÁMARA:")
    print(f" - Fabricante: {labeled_exif.get('Make', 'Desconocido')}")
    print(f" - Modelo: {labeled_exif.get('Model', 'Desconocido')}")
    print(f" - Software: {labeled_exif.get('Software', 'Desconocido')}")

    print("\n📅 FECHA Y HORA:")
    print(f" - Original: {labeled_exif.get('DateTimeOriginal', 'No encontrada')}")
    
    print("\n📍 GEOLOCALIZACIÓN (GPS):")
    if lat and lon:
        print(f" - Latitud: {lat}")
        print(f" - Longitud: {lon}")
        print(f" - Enlace Maps: http://maps.google.com/?q={lat},{lon}")
        print("\n ⚠️ ¡ALERTA DE PRIVACIDAD! Esta imagen contiene la ubicación exacta.")
    else:
        print(" - ❌ No se encontraron coordenadas GPS en esta imagen.")
        print(" (Nota: Asegúrate de tener la 'Ubicación' activada en la cámara de tu móvil)")

    print("\n" + "-"*50 + "\n")

def main():
    parser = argparse.ArgumentParser(description="ExifExtractor: Herramienta Forense de Metadatos")
    parser.add_argument("image", help="Ruta al archivo de imagen (JPG/JPEG)")
    args = parser.parse_args()

    raw_exif = get_exif_data(args.image)
    
    if raw_exif:
        labeled_exif = get_labeled_exif(raw_exif)
        geotags = get_geotagging(raw_exif)
        # Ahora esto ya no fallará aunque no haya GPS
        lat, lon = get_lat_lon(geotags)
        print_report(args.image, labeled_exif, lat, lon)
    else:
        print("❌ No se encontró información EXIF en esta imagen.")

if __name__ == "__main__":
    main()
