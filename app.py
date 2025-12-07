# PataAmiga - Guía Canina de San Miguel

import streamlit as st
import pandas as pd
import folium 
from streamlit_folium import st_folium

st.set_page_config(
    page_title="PataAmiga - Tu Guía Canina",
    page_icon="🐶",
    layout="wide"
)

df_lugares = pd.read_excel('lugares.xlsx')


paginas = ["🐾 Presentación", "🐶Guia de alimentos", "🤓​Encuesta para perritos"]
pagina_seleccionada = st.sidebar.selectbox('Selecciona una sección', paginas)

if pagina_seleccionada == "🐾 Presentación":
    st.markdown("<h1 style='text-align: center;'>🐾 ¡Bienvenido a PataAmiga!</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center;'>Tu guía canina en San Miguel 🐶📍</h3>", unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align: center; margin: 30px 0;'>
        <img src="https://cdn-icons-png.flaticon.com/512/2138/2138440.png" width="200">
    </div>
    """, unsafe_allow_html=True)   


    st.markdown("""
    <div class='info-box'>
    <p style='font-size: 16px; text-align: justify;'>
    ¡Hola! 👋Este es un proyecto creado para facilitar la vida de los dueños de perritos en San Miguel, Lima – Perú.
    Convivir con una mascota es una alegría❤️, pero también implica responsabilidades, decisiones rápidas y, muchas veces, búsquedas interminables en internet. Por eso nace PataAmiga, una plataforma web interactiva que reúne en un solo lugar toda la información que necesitas para cuidar, atender y disfrutar mejor del tiempo con tu peludo 🐕✨.
    </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class='info-box'>
    <h3>🐾 ¿Qué es PataAmiga?</h3>
    <p style='font-size: 16px; text-align: justify;'>
    PataAmiga es una guía digital pensada para ayudarte a decidir qué hacer con tu mascota según el momento y la necesidad. <br> <br>
    Ya sea que:  <br> <br> 
    *estés frente a una emergencia veterinaria 🚑 <br>
    *quieras saber a dónde ir para pasear o jugar 🏞️ <br>
    *busques un lugar pet-friendly donde compartir un café ☕🐾 <br>


    La plataforma te muestra opciones claras, cercanas y confiables dentro de tu distrito.
    Todo de forma visual, sencilla y rápida.

    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='info-box'>
    <h3>🐶 ¿Qué ofrece la página?</h3>
    </div>
    """, unsafe_allow_html=True)
    
    

    
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div style='background-color: beige; padding: 20px; border-radius: 10px; text-align: center;'>
        <h3>🗺️ Mapas interactivos</h3>
        <p>Ubica fácilmente:<br>
        Veterinarias<br>
        Espacios y actividades caninas<br>
        Lugares pet-friendly<br><br>
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style='background-color: beige; padding: 20px; border-radius: 10px; text-align: center;'>
        <h3>🐾 Guía para dueños de mascotas</h3>
        <p>Información útil que te ayuda a tomar decisiones responsables sobre el cuidado de tu perro.
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div style='background-color: beige; padding: 20px; border-radius: 10px; text-align: center;'>
        <h3>🎯 Sistema de recomendación simple: 
        </h3>
        <p>La plataforma te orienta según tu situación:<br>
        ¿Es una emergencia?<br>
        ¿Tu mascota está aburrida?<br>
        ¿Buscas un paseo rápido o un plan tranquilo?<br></p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='info-box'>
    <h3>💡¿Por qué esta guía?</h3>
    <p style='font-size: 16px; text-align: justify;'>
    
    Ser dueño de un perro significa estar preparado 🐕🦺.<br>
    Muchas veces necesitamos información rápida y confiable, pero esta se encuentra dispersa entre Google Maps, redes sociales y reseñas poco claras.<br><br>
    PataAmiga nace para resolver ese problema:<br><br>
    ✅ Centraliza la información<br>
    ✅ Facilita la toma de decisiones<br>
    ✅ Promueve el bienestar animal<br>
    ✅ Incentiva una tenencia responsable<br><br>
    Es una herramienta pequeña, pero pensada para tener un impacto real en el día a día de los dueños de mascotas 🧡.

    </p>
    </div>
    """, unsafe_allow_html=True)
      
    st.image("inicioimagen.jpg", use_container_width=True)


elif pagina_seleccionada == "🐶Guia de alimentos":
    st.title("GUIA ALIMENTOS")
    st.info("¡LOS PERMITIDOS y PROHIBIDOS!🙂🙃 Para que sepas qué darle y qué no")
    
    st.image("alimentosqsino1024.jpg", use_container_width=True)

    
    permitidos = [
        "pollo", "carne", "pavo", "pescado", "huevo",
        "arroz blanco", "arroz integral", "avena", "fruta", "papa",
        "camote", "zanahoria", "brócoli", "calabaza", "zapallo", "espárragos",
        "pepino", "manzana sin semillas", "pera", "sandía", "melón", "plátano",
        "fresas", "arándanos", "rábano", "yogurt natural sin azúcar", "queso bajo en grasa",
        "aceite de coco", "aceite de oliva", "mantequilla de maní sin azúcar",
        "pan integral en poca cantidad", "hígado", "corazón de res", "caldo natural sin sal"
    ]

    no_permitidos = [
        "chocolate", "cebolla", "ajo", "cebolla", "ajo cocido", "uvas", "pasas",
        "palta", "alcohol", "café", "té", "bebidas energizantes", "xilitol", "dulces",
        "caramelos", "chicle", "pan dulce", "sal", "grasa",
        "picante", "huesos cocidos", "huesos pequeños", "pescado crudo",
        "carne cruda", "leche", "helado", "tocino", "salchicha", "jamón", "embutidos",
        "comida procesada", "papas fritas", "snacks humanos", "masa cruda", "levadura",
        "nuez moscada", "nueces", "maní"
    ]

    st.subheader("Consulta un alimento")
    alimento_buscar = st.text_input("Escribe el nombre del alimento (ej: manzana, chocolate, pollo):")
    if alimento_buscar:
        alimento_buscar = alimento_buscar.lower().strip()
        
        encontrado = False

        for alimento in permitidos:
            if alimento == alimento_buscar:
                st.markdown(f"""
                <div>
                <h3>✅ {alimento.upper()}</h3>
                <p><strong>Estado:</strong> SEGURO</p>
                <p>PUEDE COMERLO</p>
                </div>
                """, unsafe_allow_html=True)
                encontrado = True
                break

        if not encontrado:
            for alimento in no_permitidos:
                if alimento == alimento_buscar:
                    st.markdown(f"""
                    <div>
                    <h3>⛔ {alimento.upper()}</h3>
                    <p><strong>Estado:</strong> TÓXICO</p>
                    <p>⚠️ NO SEGURO</p>
                    </div>
                    """, unsafe_allow_html=True)
                    encontrado = True
                    break
        
        if not encontrado:
            st.warning(f"No se encontró información sobre '{alimento_buscar}'. Consulta con tu veterinario.")

elif pagina_seleccionada == "🤓​Encuesta para perritos":
    st.title("🐶 ENCUESTA:")
    st.info(" “Conozcamos a tu perro”")

    st.subheader("Pregunta 1: ¿Qué necesitas ahora con tu mascota?")
    necesidad = st.radio(
        "Selecciona una opción:",
        ["Selecciona una opción",
         "🆘 Emergencia veterinaria",
         "🐾 Busco un servicio para mi mascota",
         "☕ Ir a un café pet-friendly",
         "🌳 Pasear al parque"],
        key="necesidad"
    )
     # Segunda pregunta: solo aparece si ya contestó la primera
    # Aquí usamos checkboxes para que pueda elegir una o ambas opciones
    precio_checked = False
    calificacion_checked = False
    if necesidad != "Selecciona una opción":
        st.markdown("---")
        st.subheader("Pregunta 2: ¿Qué es lo más importante para ti?")
        st.write("Selecciona uno o ambos:")
        precio_checked = st.checkbox("💰 Precio accesible (lugares económicos según zona)", key="precio")
        calificacion_checked = st.checkbox("⭐ Buena calificación (4.5 estrellas o más)", key="calificacion")


 # Tercera pregunta solo aparece para opciones de veterinarias
    # Las opciones cambian dependiendo si es emergencia o servicio normal
    servicio = None
    if (necesidad == "🆘 Emergencia veterinaria" or necesidad == "🐾 Busco un servicio para mi mascota") and (precio_checked or calificacion_checked):
        st.markdown("---")
        st.subheader("Pregunta 3: ¿Qué servicio necesitas?")

        # Si es emergencia, mostramos servicios de emergencia
        if necesidad == "🆘 Emergencia veterinaria":
            opciones_servicio = [
                "Selecciona una opción",
                "🔬 Rayos X / Ecografía",
                "🏥 Cirugía",
                "❓ Cualquier servicio de emergencia"
            ]
        else:  # Si es servicio normal, mostramos servicios rutinarios
            opciones_servicio = [
                "Selecciona una opción",
                "💉 Vacunación",
                "✂️ Grooming / Baño",
                "🩺 Consulta general",
                "🏨 Hospitalización",
                "❓ Cualquier servicio"
            ]

        servicio = st.radio("Selecciona una opción:", opciones_servicio, key="servicio")

          # Verificamos si el usuario completó todas las preguntas necesarias
    preguntas_completas = False
    if necesidad == "🆘 Emergencia veterinaria" or necesidad == "🐾 Busco un servicio para mi mascota":
        # Para veterinarias necesitamos las 3 preguntas
        preguntas_completas = ((precio_checked or calificacion_checked) and
                              servicio and servicio != "Selecciona una opción")
    else:
        # Para café y parque solo necesitamos 2 preguntas
        preguntas_completas = (necesidad != "Selecciona una opción" and
                              (precio_checked or calificacion_checked))
        
    if preguntas_completas:
        st.markdown("---")
        st.success("¡Perfecto! Aquí están las mejores opciones para ti y tu mascota:")

        # Primero filtramos según lo que el usuario necesita pregunta 1
        if necesidad == "🆘 Emergencia veterinaria":
            # Mostramos solo veterinarias de emergencia
            resultado = df_lugares[df_lugares['para_emergencia'] == 1].copy()
            tipo_lugar = "Veterinarias de Emergencia"

        elif necesidad == "🐾 Busco un servicio para mi mascota":
            # Mostramos todas las veterinarias (no solo emergencias)
            resultado = df_lugares[(df_lugares['tipo_lugar'] == 'veterinaria')].copy()
            tipo_lugar = "Servicios Veterinarios"

        elif necesidad == "☕ Ir a un café pet-friendly":
            # Mostramos solo cafés que aceptan mascotas
            resultado = df_lugares[df_lugares['para_cafe'] == 1].copy()
            tipo_lugar = "Lugares Pet-Friendly"

        else:  # Si eligió pasear al parque
            # Mostramos parques y lugares para pasear
            resultado = df_lugares[df_lugares['para_paseo'] == 1].copy()
            tipo_lugar = "Parques y Actividades"

        # Ahora aplicamos los filtros de precio y calificación pregunta 2
        if precio_checked:
            # Filtramos solo lugares económicos
            resultado = resultado[resultado['precio_economico'] == 1]

        if calificacion_checked:
            # Filtramos solo lugares con 4.5 estrellas o más
            resultado = resultado[resultado['calificacion'] >= 4.5]   

        # Por último, filtramos por el servicio específico pregunta 3 solo para vets
        if necesidad == "🆘 Emergencia veterinaria":
            if servicio == "🔬 Rayos X / Ecografía":
                resultado = resultado[resultado['ofrece_rayosx'] == 1]
            elif servicio == "🏥 Cirugía":
                resultado = resultado[resultado['ofrece_cirugia'] == 1]
                # Si eligió "Cualquier servicio" no filtramos más

        elif necesidad == "🐾 Busco un servicio para mi mascota":
            if servicio == "💉 Vacunación":
                resultado = resultado[resultado['ofrece_vacunacion'] == 1]
            elif servicio == "✂️ Grooming / Baño":
                resultado = resultado[resultado['ofrece_grooming'] == 1]
            elif servicio == "🩺 Consulta general":
                resultado = resultado[resultado['ofrece_consulta_general'] == 1]
            elif servicio == "🏨 Hospitalización":
                resultado = resultado[resultado['ofrece_hospitalizacion'] == 1]

        if not resultado.empty:
            st.subheader(f"📍 {tipo_lugar} recomendados:")

            mapa_general = folium.Map(location=[-12.077, -77.087], zoom_start=14)

            # Agregamos un marcador por cada lugar encontrado
            for idx, row in resultado.iterrows():
                # Verificamos que tenga coordenadas válidas
                if pd.notna(row['latitud']) and pd.notna(row['longitud']):
                    # Creamos un marcador circular azul
                    folium.CircleMarker(
                        location=[row['latitud'], row['longitud']],
                        radius=8,
                        popup=row['nombre'],
                        color='blue',
                        fill=True,
                        fillColor='blue'
                    ).add_to(mapa_general)

            # Mostramos el mapa en la página
            st_folium(mapa_general, width=700, height=400)


            # Ahora mostramos la información detallada de cada lugar
            for idx, row in resultado.iterrows():
                st.markdown("---")
                st.markdown(f"### {row['nombre']}")
                st.write(f"📍 **Dirección:** {row['direccion']}")
                st.write(f"🕒 **Horario:** {row['horario']}")
                st.write(f"⭐ **Calificación:** {row['calificacion']}/5")

                # Solo mostramos el teléfono si tiene uno válido
                if pd.notna(row['telefono']) and str(row['telefono']) != '' and str(row['telefono']) != 'nan':
                    st.write(f"📞 **Teléfono:** {row['telefono']}")

                # Si atiende 24 horas, lo destacamos
                if row['atencion_24h'] == 1:
                    st.write("🚨 **Atención 24 horas**")

                # Mostramos la descripción si tiene
                if pd.notna(row['descripcion']) and str(row['descripcion']) != 'nan':
                    st.write(f"ℹ️ **Tipo:** {row['descripcion']}")

                # Si es veterinaria, mostramos todos los servicios que ofrece
                if row['tipo_lugar'] == 'veterinaria':
                    servicios_disponibles = []
                    if row['ofrece_vacunacion'] == 1:
                        servicios_disponibles.append("💉 Vacunación")
                    if row['ofrece_rayosx'] == 1:
                        servicios_disponibles.append("🔬 Rayos X")
                    if row['ofrece_grooming'] == 1:
                        servicios_disponibles.append("✂️ Grooming")
                    if row['ofrece_cirugia'] == 1:
                        servicios_disponibles.append("🏥 Cirugía")
                    if row['ofrece_hospitalizacion'] == 1:
                        servicios_disponibles.append("🏨 Hospitalización")

                    # Mostramos la lista de servicios
                    if servicios_disponibles:
                        st.write(f"**Servicios:** {', '.join(servicios_disponibles)}")

                # Si tiene redes sociales, mostramos el enlace
                if pd.notna(row['red_social']) and str(row['red_social']) != 'nan':
                    st.markdown(f"[📱 Redes Sociales]({row['red_social']})")

        else:
            # Si no hay resultados, mostramos un mensaje
            st.warning("😔 No se encontraron lugares que coincidan con tus preferencias. Intenta con otras opciones.")
        
    elif necesidad != "Selecciona una opción":
        # Si empezó a responder pero no terminó, le pedimos que complete
        st.info("👆 Por favor completa todas las preguntas para ver las recomendaciones")