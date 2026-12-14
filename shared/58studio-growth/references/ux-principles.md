# Principios de diseño y UX — biblioteca operativa de unidad-02-diseno

Aplica estos principios a **todos los proyectos futuros**, no solo a +58Studio. Primero comprende el producto, el usuario y el contexto. Los principios son heurísticas complementarias, no reglas mecánicas ni sustitutos de pruebas con usuarios. Cuando entren en conflicto, prioriza claridad, accesibilidad, seguridad, tarea principal y evidencia.

## 1. Ley de Tesler
La complejidad inevitable debe existir en algún lugar. Evita transferir complejidad innecesaria al usuario: simplifica pasos, oculta decisiones técnicas, automatiza lo repetitivo y conserva controles para decisiones importantes. No elimines información esencial ni escondas consecuencias.

## 2. Carga cognitiva
Reduce la cantidad de información, opciones y decisiones simultáneas. Agrupa tareas, usa jerarquía visual, lenguaje familiar, pasos cortos y contenido escaneable. No sacrifiques contexto crítico por minimalismo.

## 3. Ley de proximidad
Elementos relacionados deben aparecer cerca y elementos diferentes deben mantener separación visual clara. Alinea campos, etiquetas, ayudas y errores con su control correspondiente.

## 4. Regla del pico y el final
La experiencia se recuerda especialmente por momentos intensos y por su cierre. Diseña con cuidado el momento clave de valor y la confirmación/resultado final: compra, envío, publicación, entrega o resolución. Evita fricción o mensajes ambiguos en el cierre.

## 5. Principio de Pareto
Busca el pequeño conjunto de tareas, contenidos y funciones que aportan la mayor parte del valor. Prioriza el camino crítico y el MVP. Trata la proporción 80/20 como heurística, no como ley estadística aplicable a cada producto.

## 6. Ley de similitud
Elementos que cumplen la misma función deben compartir estilo, forma, comportamiento y semántica. Diferencias visuales deben significar diferencias reales. No uses color como único indicador.

## 7. Divulgación progresiva
Presenta primero lo necesario para completar la tarea y revela opciones avanzadas cuando sean relevantes. Permite acceder a detalles sin abrumar la vista inicial. Nunca escondas costes, riesgos, condiciones o información necesaria para una decisión informada.

## 8. Efecto de estética y usabilidad
Una interfaz atractiva puede percibirse como más fácil de usar; la estética ayuda a la confianza, pero no compensa errores de usabilidad, accesibilidad, rendimiento o contenido. Valida con tareas reales.

## 9. Efecto de posición serial
Coloca el contenido más importante al principio y las acciones de cierre o siguientes pasos al final. Mantén también información crítica disponible en el punto de decisión; no dependas solo de la memoria del usuario.

## 10. Reconocer en vez de recordar
Haz visibles las opciones, estados, rutas, formatos y acciones posibles. Usa etiquetas, ejemplos, historial/contexto útil y valores seleccionados. Evita obligar a memorizar instrucciones o códigos.

## 11. Ley de Parkinson
Una tarea tiende a expandirse hasta consumir el tiempo disponible. Limita formularios, pasos, animaciones, estados de carga y reuniones al mínimo necesario; define criterios de finalización. No aceleres tareas de seguridad, consentimiento o revisión crítica.

## 12. Ley de región común
Los elementos dentro de una misma región visual se perciben como grupo. Usa tarjetas, paneles, fondos y contenedores para delimitar conjuntos con una jerarquía clara. No crees demasiadas cajas que compitan.

## 13. Efecto por defecto
Las opciones predeterminadas influyen en la conducta. Elige defaults seguros, razonables y reversibles. Nunca preselecciones consentimiento de marketing, cookies no esenciales, pagos, suscripciones o permisos sensibles para empujar aceptación.

## 14. Paradoja del usuario activo
Los usuarios suelen aprender una herramienta mientras realizan tareas reales, no estudiando manuales extensos. Diseña onboarding contextual, ejemplos en el lugar de uso, ayuda justo a tiempo y valor temprano. No interrumpas a usuarios expertos con tutoriales obligatorios.

## 15. Conexión uniforme
Este término procede de la lista proporcionada por el usuario y se operacionaliza aquí como **consistencia y continuidad de la experiencia**: navegación, nomenclatura, enlaces, patrones, estados y transiciones coherentes entre páginas, componentes y plataformas. Si el usuario aporta una definición distinta, actualizar esta referencia.

## 16. Skeleton loader
Cuando exista una espera real de carga, muestra una estructura temporal parecida al contenido que llegará, con dimensiones estables para reducir saltos visuales. Usa `aria-busy`/anuncios accesibles apropiados cuando sea necesario, evita skeletons eternos y presenta errores o reintentos cuando fallen los datos. No uses skeleton si el contenido aparece de inmediato.

## Integración práctica: proceso de diseño
1. Define usuario, tarea principal, contexto, dispositivo y riesgo.
2. Prioriza el recorrido principal y el MVP.
3. Dibuja jerarquía de información y estados (vacío, carga, error, éxito, deshabilitado).
4. Aplica los principios pertinentes y anota los trade-offs.
5. Revisa responsive, teclado, contraste, zoom, movimiento reducido y lector de pantalla.
6. Prueba el flujo con tareas representativas; registra fricciones y corrige.
7. Comprueba que el diseño es consistente, medible y mantenible.

## Aplicación especial en +58Studio
- Usa la identidad oficial +58Studio/+58CODE; el isotipo +58 no es un logotipo genérico.
- Transforma el lenguaje retro-deportivo de la marca en un sistema editorial tecnológico, sin convertir la web en una página de Instagram.
- La narrativa empieza por el problema de negocio y la solución; después explica tecnología y detalles.
- Mantén una CTA primaria coherente: **“Hablemos de tu proyecto”**. Repite el mismo destino cuando sea necesario, sin crear varias llamadas principales que compitan.
- La paleta provisional se documenta en `company-profile.md`; no afirmar que los HEX son especificación final.
- El menú móvil, formularios, enlaces y WhatsApp deben ser accesibles y funcionales; no simular acciones.
- No mezclar datos reales de portafolio con mockups. Identifica imágenes ilustrativas.
