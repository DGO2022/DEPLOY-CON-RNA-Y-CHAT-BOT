import streamlit as st
import pandas as pd
import altair as alt

# Configuración de la página
st.set_page_config(
    page_title="Sistema Predictor - Vista Profesor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- DATOS INICIALES (Portado de lib/student-names.ts) ---
INITIAL_STUDENTS = [
    # Grupo 1
    {"name": "Carlos Eduardo Mendoza", "group": 1},
    {"name": "María Alejandra Rodríguez", "group": 1},
    {"name": "Juan Pablo Sánchez", "group": 1},
    {"name": "Sofía Gabriela Torres", "group": 1},
    {"name": "Diego Andrés Flores", "group": 1},
    {"name": "Laura Marcela Gómez", "group": 1},
    {"name": "Miguel Antonio Reyes", "group": 1},
    {"name": "Valentina Rosa Díaz", "group": 1},
    {"name": "Ricardo Felipe Castillo", "group": 1},
    {"name": "Camila Josefina Martínez", "group": 1},
    {"name": "Fernando Luis Vargas", "group": 1},
    {"name": "Isabella Sofía Moreno", "group": 1},
    {"name": "Andrés Guillermo Navarro", "group": 1},
    {"name": "Paula Andrea Romero", "group": 1},
    {"name": "Javier Raúl Cortés", "group": 1},
    {"name": "Martina Isabel Salazar", "group": 1},
    {"name": "Sergio Gabriel Hidalgo", "group": 1},
    {"name": "Daniela Cristina Pineda", "group": 1},
    {"name": "Cristóbal Maximiliano Cruz", "group": 1},
    {"name": "Alejandra Valentina Suárez", "group": 1},
    {"name": "Roberto Francisco Jiménez", "group": 1},
    {"name": "Gabriela Monserrat Vega", "group": 1},
    {"name": "Mateo Sebastián Acosta", "group": 1},
    {"name": "Anita Lorena Escobar", "group": 1},
    {"name": "Víctor Enrique Medina", "group": 1},
    {"name": "Catalina Beatriz Zambrano", "group": 1},
    {"name": "Raúl Óscar Montenegro", "group": 1},
    {"name": "Emilia Francisca Quintana", "group": 1},
    {"name": "Ignacio Leopoldo Aguirre", "group": 1},
    {"name": "Violeta María Concha", "group": 1},
    # Grupo 2
    {"name": "Óscar Alfredo Donoso", "group": 2},
    {"name": "Constanza Isabel Flores", "group": 2},
    {"name": "Pablo Arturo Santana", "group": 2},
    {"name": "Rosario Eugenia Bravo", "group": 2},
    {"name": "Humberto Manuel Correa", "group": 2},
    {"name": "Begoña Micaela Sandoval", "group": 2},
    {"name": "Tomás Leopoldo Velázquez", "group": 2},
    {"name": "Francisca Soledad Vera", "group": 2},
    {"name": "Alejandro Ramón Camacho", "group": 2},
    {"name": "Cecilia Josefina Peña", "group": 2},
    {"name": "Guillermo Alberto Herrera", "group": 2},
    {"name": "Mercedes Antonia Soto", "group": 2},
    {"name": "Fabio Enrique López", "group": 2},
    {"name": "Graciela Margarita Fuentes", "group": 2},
    {"name": "Claudio Esteban Molina", "group": 2},
    {"name": "Adriana Marcela Prieto", "group": 2},
    {"name": "Eugenio Rodrigo Carrasco", "group": 2},
    {"name": "Silvia Amparo Arévalo", "group": 2},
    {"name": "Gerardo Joaquín Ibáñez", "group": 2},
    {"name": "Roxana Liliana Gutiérrez", "group": 2},
    {"name": "Leoncio Simón Osoria", "group": 2},
    {"name": "Natalia Claudia Maturana", "group": 2},
    {"name": "Pío Ismael Burgos", "group": 2},
    {"name": "Elena Verónica Barrios", "group": 2},
    {"name": "Florencio Aurelio Carvajal", "group": 2},
    {"name": "Irene Esperanza Quirós", "group": 2},
    {"name": "Vicente Erasmo Arriagada", "group": 2},
    # Grupo 3
    {"name": "Abelardo Mariano Pereira", "group": 3},
    {"name": "Dominga Rufina Espinoza", "group": 3},
    {"name": "Aníbal Fernando Araya", "group": 3},
    {"name": "Elsa Gregoria Valenzuela", "group": 3},
    {"name": "Basilio Adolfo Quezada", "group": 3},
    {"name": "Herminia Petronila Valdivia", "group": 3},
    {"name": "Casimiro Liborio Sepúlveda", "group": 3},
    {"name": "Isolde Herminia Henríquez", "group": 3},
    {"name": "Darío Eleuterio Labrador", "group": 3},
    {"name": "Filomena Escolástica Munoz", "group": 3},
    {"name": "Exequiel Timoteo Carrillo", "group": 3},
    {"name": "Gesualda Milagros Osorio", "group": 3},
    {"name": "Fortunato Cornelio Beltrán", "group": 3},
    {"name": "Hercilia Venancia Navarrete", "group": 3},
    {"name": "Hilario Emigdio Sánchez", "group": 3},
    {"name": "Idalia Severina Landeta", "group": 3},
    {"name": "Isidro Eutimio Contreras", "group": 3},
    {"name": "Josefina Teodora Peña", "group": 3},
    {"name": "Leodegario Cándido Montoya", "group": 3},
    {"name": "Magdalena Adelaida Chacón", "group": 3},
    {"name": "Nemesio Ubaldo Ramírez", "group": 3},
    {"name": "Orinda Enriqueta Luque", "group": 3},
    {"name": "Pascasio Victorino Rivera", "group": 3},
]

# --- LÓGICA DE PREDICCIÓN (Portado de lib/predictor.ts) ---
def get_asistencia_level(value):
    if value < 50: return "baja"
    if value < 70: return "regular"
    return "frecuente"

def get_sueno_level(value):
    if value < 6: return "insuficientes"
    if value <= 8: return "adecuadas"
    return "excesivo"

def get_estudio_level(value):
    if value < 2: return "pocas"
    if value < 6: return "moderadas"
    return "muchas"

def get_salud_mental_level(value):
    if value < 2: return "mala"
    if value < 6: return "media"
    return "buena"

def predict_performance(asistencia, horas_sueno, horas_estudio, salud_mental):
    score = 0
    riesgo_desercion = "bajo"

    # Score por asistencia (0-25 puntos)
    asistencia_level = get_asistencia_level(asistencia)
    if asistencia_level == "frecuente": score += 25
    elif asistencia_level == "regular": score += 15
    else: score += 5

    # Score por sueño (0-25 puntos)
    sueno_level = get_sueno_level(horas_sueno)
    if sueno_level == "adecuadas": score += 25
    elif sueno_level == "insuficientes": score += 8
    else: score += 15

    # Score por estudio (0-25 puntos)
    estudio_level = get_estudio_level(horas_estudio)
    if estudio_level == "muchas": score += 25
    elif estudio_level == "moderadas": score += 18
    else: score += 8

    # Score por salud mental (0-25 puntos)
    salud_level = get_salud_mental_level(salud_mental)
    if salud_level == "buena": score += 25
    elif salud_level == "media": score += 15
    else: score += 5

    # Determinar calificación según score
    calificacion = "bajo"
    if score >= 70:
        calificacion = "alto"
        riesgo_desercion = "bajo"
    elif score >= 50:
        calificacion = "regular"
        riesgo_desercion = "medio"
    else:
        calificacion = "bajo"
        riesgo_desercion = "alto"

    # Lógica adicional para riesgo de deserción
    if asistencia_level == "baja" or sueno_level == "insuficientes" or salud_level == "mala":
        if riesgo_desercion == "bajo": riesgo_desercion = "medio"
        elif riesgo_desercion == "medio": riesgo_desercion = "alto"

    return {
        "calificacion": calificacion,
        "riesgo": riesgo_desercion,
        "score": score,
        "detalles": {
            "asistencia": asistencia_level,
            "sueno": sueno_level,
            "estudio": estudio_level,
            "saludMental": salud_level,
        }
    }

# --- ESTADO DE LA APLICACIÓN ---
if "students" not in st.session_state:
    # Inicializar estudiantes con IDs y emails generados
    students_data = []
    for idx, s in enumerate(INITIAL_STUDENTS):
        student_id = f"std-{s['group']}-{idx + 1}"
        email = f"{s['name'].lower().replace(' ', '.')}@universidad.edu"
        students_data.append({
            "id": student_id,
            "name": s["name"],
            "email": email,
            "group": s["group"],
            "evaluation": None,
            "results": None
        })
    st.session_state.students = students_data

# --- FUNCIONES DE UI ---

@st.dialog("Evaluar Estudiante")
def evaluate_student_dialog(student):
    st.write(f"**Estudiante:** {student['name']}")
    st.write(f"**Grupo:** {student['group']}")
    
    with st.form("evaluation_form"):
        col1, col2 = st.columns(2)
        with col1:
            asistencia = st.number_input("Asistencia (0-100)", min_value=0, max_value=100, step=1)
            horas_sueno = st.number_input("Sueño (0-10)", min_value=0, max_value=10, step=1)
        with col2:
            horas_estudio = st.number_input("Estudio (0-9)", min_value=0, max_value=9, step=1)
            salud_mental = st.number_input("Salud Mental (0-10)", min_value=0, max_value=10, step=1)
            
        submitted = st.form_submit_button("Evaluar Estudiante", type="primary")
        
        if submitted:
            # Validaciones extra (aunque number_input ya restringe)
            if not (0 <= asistencia <= 100):
                st.error("Asistencia debe estar entre 0 y 100")
                return
            if not (0 <= horas_sueno <= 10):
                st.error("Sueño debe estar entre 0 y 10")
                return
            if not (0 <= horas_estudio <= 9):
                st.error("Estudio debe estar entre 0 y 9")
                return
            if not (0 <= salud_mental <= 10):
                st.error("Salud Mental debe estar entre 0 y 10")
                return

            # Calcular predicción
            prediction = predict_performance(asistencia, horas_sueno, horas_estudio, salud_mental)
            
            # Actualizar estado
            for s in st.session_state.students:
                if s["id"] == student["id"]:
                    s["evaluation"] = {
                        "asistencia": asistencia,
                        "horasSueno": horas_sueno,
                        "horasEstudio": horas_estudio,
                        "saludMental": salud_mental
                    }
                    s["results"] = prediction
                    break
            
            st.rerun()

def get_stats():
    students = st.session_state.students
    evaluated = [s for s in students if s["results"]]
    
    return {
        "total": len(students),
        "evaluated": len(evaluated),
        "alto": len([s for s in evaluated if s["results"]["calificacion"] == "alto"]),
        "regular": len([s for s in evaluated if s["results"]["calificacion"] == "regular"]),
        "bajo": len([s for s in evaluated if s["results"]["calificacion"] == "bajo"]),
    }

# --- LAYOUT PRINCIPAL ---

# Header
stats = get_stats()

# Custom CSS for Premium Design
st.markdown("""
<style>
    /* Global Settings */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Cards */
    .stCard {
        background-color: var(--secondary-background-color);
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        border: 1px solid rgba(128, 128, 128, 0.2);
        transition: all 0.2s ease-in-out;
    }
    .stCard:hover {
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        border-color: var(--primary-color);
    }
    
    /* Metrics */
    div[data-testid="stMetric"] {
        background-color: var(--secondary-background-color);
        border-radius: 12px;
        padding: 16px;
        border: 1px solid rgba(128, 128, 128, 0.2);
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.875rem;
        color: var(--text-color);
        opacity: 0.8;
        font-weight: 500;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.875rem;
        font-weight: 700;
        color: var(--text-color);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        border-radius: 8px;
        background-color: var(--secondary-background-color);
        color: var(--text-color);
        font-weight: 600;
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 0 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: var(--primary-color) !important;
        color: white !important;
        border: none;
    }
    
    /* Custom Badges */
    .badge {
        display: inline-flex;
        align-items: center;
        padding: 0.125rem 0.625rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        line-height: 1rem;
    }
    .badge-green { background-color: rgba(34, 197, 94, 0.2); color: #22c55e; border: 1px solid rgba(34, 197, 94, 0.3); }
    .badge-amber { background-color: rgba(245, 158, 11, 0.2); color: #f59e0b; border: 1px solid rgba(245, 158, 11, 0.3); }
    .badge-red { background-color: rgba(239, 68, 68, 0.2); color: #ef4444; border: 1px solid rgba(239, 68, 68, 0.3); }
    .badge-blue { background-color: rgba(59, 130, 246, 0.2); color: #3b82f6; border: 1px solid rgba(59, 130, 246, 0.3); }
    
    /* Student Item */
    .student-item {
        background-color: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.2);
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 12px;
        transition: all 0.2s;
    }
    .student-item:hover {
        border-color: var(--primary-color);
        transform: translateY(-2px);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    
    /* Headers */
    h1, h2, h3 { color: var(--text-color) !important; }
    p, span { color: var(--text-color); }
    
</style>
""", unsafe_allow_html=True)
# Tabs Principales
tab_estudiantes, tab_reporte, tab_analisis = st.tabs(["📚 Estudiantes", "📄 Reporte", "📊 Análisis"])

# --- TAB: ESTUDIANTES ---
with tab_estudiantes:
    st.markdown("<br>", unsafe_allow_html=True)
    tab_g1, tab_g2, tab_g3 = st.tabs(["Grupo 1", "Grupo 2", "Grupo 3"])
    
    groups = {1: tab_g1, 2: tab_g2, 3: tab_g3}
    
    for group_num, tab in groups.items():
        with tab:
            group_students = [s for s in st.session_state.students if s["group"] == group_num]
            
            # Stats del grupo
            g_evaluated = [s for s in group_students if s["results"]]
            
            st.markdown(f"""
            <div style="display: flex; gap: 1rem; margin-bottom: 1.5rem;">
                <span class="badge badge-blue">Total: {len(group_students)}</span>
                <span class="badge badge-green">Evaluados: {len(g_evaluated)}</span>
            </div>
            """, unsafe_allow_html=True)
            
            for student in group_students:
                # Contenedor personalizado para cada estudiante
                with st.container():
                    # Usamos columnas nativas pero dentro de un contenedor estilizado visualmente por CSS
                    st.markdown('<div class="student-item">', unsafe_allow_html=True)
                    c1, c2, c3 = st.columns([3, 4, 2])
                    
                    with c1:
                        st.markdown(f"### {student['name']}")
                        st.markdown(f"<span style='color: var(--text-color); opacity: 0.7; font-size: 0.9rem;'>{student['email']}</span>", unsafe_allow_html=True)
                        
                    with c2:
                        if student["results"]:
                            res = student["results"]
                            
                            # Badges HTML
                            badges_html = ""
                            if res['calificacion'] == "alto":
                                badges_html += f'<span class="badge badge-green">Rendimiento: ALTO ({res["score"]}%)</span> '
                            elif res['calificacion'] == "regular":
                                badges_html += f'<span class="badge badge-amber">Rendimiento: REGULAR ({res["score"]}%)</span> '
                            else:
                                badges_html += f'<span class="badge badge-red">Rendimiento: BAJO ({res["score"]}%)</span> '
                                
                            if res['riesgo'] == "bajo":
                                badges_html += f'<span class="badge badge-green">Riesgo: BAJO</span>'
                            elif res['riesgo'] == "medio":
                                badges_html += f'<span class="badge badge-amber">Riesgo: MEDIO</span>'
                            else:
                                badges_html += f'<span class="badge badge-red">Riesgo: ALTO</span>'
                            
                            st.markdown(badges_html, unsafe_allow_html=True)
                            
                            # Detalles
                            with st.expander("Ver detalles"):
                                d = res["detalles"]
                                col_d1, col_d2, col_d3, col_d4 = st.columns(4)
                                col_d1.caption(f"Asistencia: {student['evaluation']['asistencia']}%")
                                col_d2.caption(f"Sueño: {student['evaluation']['horasSueno']}h")
                                col_d3.caption(f"Estudio: {student['evaluation']['horasEstudio']}h")
                                col_d4.caption(f"Salud: {student['evaluation']['saludMental']}/10")
                        else:
                            st.markdown('<span class="badge" style="background-color: rgba(128,128,128,0.1); color: var(--text-color); opacity: 0.7;">No evaluado</span>', unsafe_allow_html=True)
                            
                    with c3:
                        if student["results"]:
                            # Botón de Recomendaciones para estudiantes evaluados
                            if st.button("💡 Recomendaciones", key=f"rec_{student['id']}", use_container_width=True, type="secondary"):
                                eval_data = student['evaluation']
                                res_data = student['results']
                                
                                # Preparar texto para copiar
                                recommendation_text = f"""Estudiante: {student['name']}
Grupo: {student['group']}

DATOS DE EVALUACIÓN:
- Asistencia: {eval_data['asistencia']}%
- Horas de Sueño: {eval_data['horasSueno']}h
- Horas de Estudio: {eval_data['horasEstudio']}h
- Salud Mental: {eval_data['saludMental']}/10

RESULTADOS:
- Rendimiento: {res_data['calificacion'].upper()} ({res_data['score']}%)
- Riesgo de Deserción: {res_data['riesgo'].upper()}

Por favor, proporciona recomendaciones personalizadas para este estudiante."""
                                
                                # Guardar en session_state para mostrar en diálogo
                                st.session_state[f'show_rec_{student["id"]}'] = recommendation_text
                                st.rerun()
                        else:
                            # Botón de Evaluar para estudiantes no evaluados
                            if st.button("Evaluar", key=f"btn_{student['id']}", use_container_width=True):
                                evaluate_student_dialog(student)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Mostrar diálogo de recomendaciones si está activo
                    if f'show_rec_{student["id"]}' in st.session_state:
                        with st.expander(f"📋 Datos para copiar - {student['name']}", expanded=True):
                            st.info("� Copia este texto y pégalo en el chatbot")
                            st.text_area(
                                "Datos del estudiante",
                                value=st.session_state[f'show_rec_{student["id"]}'],
                                height=250,
                                key=f"textarea_{student['id']}"
                            )
                            
                            col_btn1, col_btn2 = st.columns(2)
                            with col_btn1:
                                chatbot_url = "https://chatgpt.com/g/g-692848782a5c8191acd9b1edff97c079-tutor-inteligente-patito-2-0"
                                st.link_button("🤖 Abrir Chatbot", chatbot_url, use_container_width=True)
                            with col_btn2:
                                if st.button("✅ Cerrar", key=f"close_rec_{student['id']}", use_container_width=True):
                                    del st.session_state[f'show_rec_{student["id"]}']
                                    st.rerun()


# --- TAB: REPORTE ---
with tab_reporte:
    evaluated_students = [s for s in st.session_state.students if s["results"]]
    
    if not evaluated_students:
        st.warning("No hay estudiantes evaluados aún.")
    else:
        # Preparar DataFrame
        data = []
        for s in evaluated_students:
            data.append({
                "Nombre": s["name"],
                "Grupo": s["group"],
                "Asistencia": f"{s['evaluation']['asistencia']}%",
                "Sueño": f"{s['evaluation']['horasSueno']}h",
                "Estudio": f"{s['evaluation']['horasEstudio']}h",
                "Salud Mental": f"{s['evaluation']['saludMental']}/10",
                "Rendimiento": s["results"]["calificacion"].upper(),
                "Score": s["results"]["score"],
                "Riesgo": s["results"]["riesgo"].upper()
            })
        
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True)
        
        # Descargar CSV
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            "Descargar Reporte CSV",
            csv,
            "reporte_estudiantes.csv",
            "text/csv",
            key='download-csv'
        )

# --- TAB: ANÁLISIS ---
with tab_analisis:
    evaluated_students = [s for s in st.session_state.students if s["results"]]
    
    if not evaluated_students:
        st.warning("No hay suficientes datos para el análisis.")
    else:
        df_analisis = pd.DataFrame([
            {
                "Rendimiento": s["results"]["calificacion"].capitalize(),
                "Riesgo": s["results"]["riesgo"].capitalize(),
                "Grupo": f"Grupo {s['group']}"
            }
            for s in evaluated_students
        ])
        
        col_charts_1, col_charts_2 = st.columns(2)
        
        with col_charts_1:
            st.subheader("Distribución de Rendimiento")
            chart_perf = alt.Chart(df_analisis).mark_arc(innerRadius=50).encode(
                theta=alt.Theta("count()", stack=True),
                color=alt.Color("Rendimiento", scale=alt.Scale(domain=['Alto', 'Regular', 'Bajo'], range=['#22c55e', '#f59e0b', '#ef4444'])),
                tooltip=["Rendimiento", "count()"]
            ).properties(height=300)
            st.altair_chart(chart_perf, use_container_width=True)
            
        with col_charts_2:
            st.subheader("Distribución de Riesgo")
            chart_risk = alt.Chart(df_analisis).mark_arc(innerRadius=50).encode(
                theta=alt.Theta("count()", stack=True),
                color=alt.Color("Riesgo", scale=alt.Scale(domain=['Bajo', 'Medio', 'Alto'], range=['#22c55e', '#f59e0b', '#ef4444'])),
                tooltip=["Riesgo", "count()"]
            ).properties(height=300)
            st.altair_chart(chart_risk, use_container_width=True)
            
        st.subheader("Comparación por Grupo")
        chart_bar = alt.Chart(df_analisis).mark_bar().encode(
            x="Grupo",
            y="count()",
            color=alt.Color("Rendimiento", scale=alt.Scale(domain=['Alto', 'Regular', 'Bajo'], range=['#22c55e', '#f59e0b', '#ef4444'])),
            tooltip=["Grupo", "Rendimiento", "count()"]
        ).properties(height=400)
        st.altair_chart(chart_bar, use_container_width=True)
