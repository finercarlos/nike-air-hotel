# Nike Air Hotel

Concepto 3D de un hotel para deportistas de alto rendimiento, tipo villa olímpica: dos cámaras de aire translúcidas apiladas.

- **Cámara verde:** planta común (gimnasio, cafetería, billar y ping-pong, descanso). La recepción y el ascensor están al final, como la meta.
- **Cámara roja:** plantas de habitaciones.
- **Fachadas:** AIR en un lado, swoosh gigante en el otro.

HTML + Three.js, sin build. Arrastra para girar, usa las flechas para recorrer las zonas, pulsa Paseo para cruzar el hotel por dentro (con la cámara sola, algo más de un minuto) y Noche para cambiar de luz.

Los muebles se modelan en Blender: `blender -b --python modelos/interiores.py` vuelve a crear `modelos/interiores.glb`. Para verlo en local hace falta un servidor (`python3 -m http.server`), porque la página carga ese archivo.

Proyecto académico de estudiante, no oficial. Nike, Air y el swoosh son marcas de Nike, Inc. y no hay vínculo con la empresa.
