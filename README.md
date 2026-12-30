# Revelación · Desde el aire

[**Descargar el video final · 171 MB**](https://github.com/djavello/revelacion-dron/releases/download/v1.0.0/Revelacion_Dron_1080.mp4) · [Versión 1.0.0](https://github.com/djavello/revelacion-dron/releases/tag/v1.0.0)

[<img src="portada.jpg" alt="La pareja en el parque" width="320">](https://github.com/djavello/revelacion-dron/releases/download/v1.0.0/Revelacion_Dron_1080.mp4)

Cinco vuelos articulan este montaje vertical. El dron acompaña la caminata, rodea el baile y se aleja para despedirse del grupo. Los vuelos ocupan 13,88 segundos, el 37 % de la pieza.

**1080 × 1920 · 24 fps · 37.79 s · H.264 y AAC**

## Montaje

Se seleccionaron 17 archivos de cámara y dron. La [línea de tiempo](timeline.json) recoge 18 segmentos y 907 fotogramas. Los intervalos de destino se expresan en fotogramas y los de origen en segundos. Los límites finales son exclusivos.

El [código de montaje](montaje.py) aplica los reencuadres y las velocidades. Las [máscaras de color](color.py) ajustan por separado la piel, los blancos, la vegetación y los azules.

## Reconstrucción

Para ver el resultado basta con descargar el MP4. La reconstrucción requiere los originales autorizados, que se mantienen privados. Los identificadores de las tomas son locales a este repositorio. Coloca las tomas en la carpeta `medios` con los nombres de la línea de tiempo y la fuente de sonido en `medios/audio.mp4`. Usa Python 3.12 en una carpeta nueva. 

```shell
python -m pip install -r requirements.txt
python montaje.py
```

El resultado se guarda en `exportacion.mp4`. La publicación no otorga licencias sobre la música ni sobre la imagen de los participantes.

## Otras ediciones

[Revelación · La celebración](https://github.com/djavello/revelacion-cinematica) · [Revelación · En dos](https://github.com/djavello/revelacion-en-dos)
