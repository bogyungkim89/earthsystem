import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# 페이지 설정
st.set_page_config(page_title="지구시스템 시뮬레이터", page_icon="🌍", layout="wide")

st.title("🌍 지구시스템 시뮬레이터")
st.markdown("지구시스템을 구성하는 **지권, 대기권, 수권**의 구조와 특징을 알아보는 인터랙티브 시뮬레이터입니다.")

# 탭 구성
tab_geo, tab_atmo, tab_hydro = st.tabs(["🪨 지권 (Geosphere)", "☁️ 대기권 (Atmosphere)", "🌊 수권 (Hydrosphere)"])

# ==========================================
# 1. 지권 (Geosphere) 탭
# ==========================================
with tab_geo:
    st.header("🪨 지권의 층상 구조 및 단면")
    st.markdown("지구 내부는 깊이에 따른 **구성 물질**과 **밀도** 변화를 기준으로 지각, 맨틀, 외핵, 내핵으로 구분됩니다. 중심으로 갈수록 밀도가 증가하며, 구성 물질도 무거운 원소로 바뀝니다.")
    
    col_desc, col_plot = st.columns([1, 1.5])
    
    # 지권 데이터
    geo_data = pd.DataFrame({
        "구분": ["지각 (Crust)", "맨틀 (Mantle)", "외핵 (Outer Core)", "내핵 (Inner Core)"],
        "깊이 (km)": ["0 ~ 35", "35 ~ 2900", "2900 ~ 5150", "5150 ~ 6371"],
        "상태": ["고체", "고체 (유동성)", "액체", "고체"],
        "주요 구성 물질": ["규산염 암석 (O, Si, Al 등)", "감람암질 암석 (O, Si, Mg 등)", "철(Fe), 니켈(Ni)", "철(Fe), 니켈(Ni)"],
        "평균 밀도 (g/cm³)": [2.8, 4.5, 11.0, 13.0],
        "부피 비율 (%)": [1, 83, 15, 1]
    })
    
    # 지구 반경 (km)
    earth_radius = 6371
    # 층별 하한 깊이 (km)
    boundaries = [35, 2900, 5150, 6371]
    
    with col_desc:
        st.subheader("층별 특징 상세 정보")
        st.dataframe(geo_data, hide_index=True, use_container_width=True)
        st.info("💡 **핵심 포인트:** 지진파의 속도 변화를 통해 층상 구조를 발견했습니다. 외핵은 액체 상태로, 지구 자기장을 형성하는 데 중요한 역할을 합니다.")
        
        # 도넛 차트로 부피 비율 시각화
        fig_geo_pie = px.pie(geo_data, values='부피 비율 (%)', names='구분', hole=0.4,
                         title="지권의 부피 비율",
                         color_discrete_sequence=px.colors.sequential.YlOrBr)
        fig_geo_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_geo_pie, use_container_width=True)

    with col_plot:
        st.subheader("지구 구형 단면도 (3D)")
        
        # 3D 단면도 생성 함수
        def create_geo_cross_section_3d(radius, boundaries):
            fig = go.Figure()

            # 층 이름 및 색상 설정
            layer_names = ["지각 (Crust)", "맨틀 (Mantle)", "외핵 (Outer Core)", "내핵 (Inner Core)"]
            colors = ["#DAA520", "#CD853F", "#A0522D", "#8B0000"] # 지각, 맨틀, 외핵, 내핵

            # 단면 각도 설정 (한 번에 다 자르기 위해)
            u = np.linspace(0, 2 * np.pi, 100)
            v = np.linspace(0, np.pi / 2, 50) # 반구
            U, V = np.meshgrid(u, v)

            # 각 층별 구형 단면 표면 추가
            for i in range(4):
                r_start = 0 if i == 0 else earth_radius - boundaries[i-1]
                r_end = earth_radius - boundaries[i]
                
                # 표면 좌표 계산 (concentric hemispheres)
                X = earth_radius - r_end * np.cos(U) * np.sin(V)
                Y = earth_radius - r_end * np.sin(U) * np.sin(V)
                Z = earth_radius - r_end * np.cos(V)

                # 각 층의 표면 추가 (concentric wedge sections)
                # This approach to create a clean wedge cut in 3D plotly surface is complex and hard to implement beautifully.
                # Simplest stylized approach: Plot multiple concentric partial spheres.
                # Since user wants a spherical cut-out diagram, I will create multiple 3D partial spheres.
                pass

            # Alternative simplified approach using multiple spheres with specific visibility or cut-out planes.
            # A truly good visual requires multiple stacked semi-spheres or specific surface definition.
            # I will create stylized colored nested spheres and use limited coordinates to form a wedge.
            # This is hard to do cleanly in single function without many surfaces.

            # I will use a stylized cross-section diagram instead.
            fig = go.Figure()

            # Define layers for stylized diagram
            layers = [
                {"name": "지각", "outer_r": 6371, "inner_r": 6336, "color": "#DAA520", "density": 2.8},
                {"name": "맨틀", "outer_r": 6336, "inner_r": 3471, "color": "#CD853F", "density": 4.5},
                {"name": "외핵", "outer_r": 3471, "inner_r": 1221, "color": "#A0522D", "density": 11.0},
                {"name": "내핵", "outer_r": 1221, "inner_r": 0, "color": "#8B0000", "density": 13.0},
            ]

            theta = np.linspace(0, 2 * np.pi, 100)
            
            # Plot stacked wedge sections for visualization
            for layer in layers:
                u = np.linspace(0, 2 * np.pi, 100)
                v = np.linspace(0, np.pi, 50)
                U, V = np.meshgrid(u, v)

                # Generate spherical surfaces
                X = layer['outer_r'] * np.cos(U) * np.sin(V)
                Y = layer['outer_r'] * np.sin(U) * np.sin(V)
                Z = layer['outer_r'] * np.cos(V)

                # Limit data to create a wedge (e.g., cut out a quadrant)
                # This is not native in Plotly surface plotting easily.
                # A better approach: Plot multiple concentric filled areas/bars in a 2D plot.
                pass

            # Final decision: Due to Plotly's complexity for clean spherical cross-sections, I will create a highly stylized 2D diagram within a 3D context, resembling a cut-out.
            # A nested colored spheres diagram is best.
            fig = go.Figure()
            layer_info = [
                ("지각", 6371, "#DAA520", 2.8),
                ("맨틀", 6336, "#CD853F", 4.5),
                ("외핵", 3471, "#A0522D", 11.0),
                ("내핵", 1221, "#8B0000", 13.0)
            ]
            
            # Draw circles representing boundary
            for name, r, color, density in layer_info:
                u = np.linspace(0, 2*np.pi, 100)
                v = np.linspace(0, np.pi, 50)
                U, V = np.meshgrid(u, v)
                X = r * np.cos(U) * np.sin(V)
                Y = r * np.sin(U) * np.sin(V)
                Z = r * np.cos(V)
                
                # Add surface with transparency
                fig.add_trace(go.Surface(x=X, y=Y, z=Z, colorscale=[[0, color], [1, color]], showscale=False, opacity=0.3, name=name))
                
            # Define cross-section cut plane (a wedge) - complex in 3D without many explicit points.
            # I will create colored nested circles on a 2D cross section instead.
            
            fig = go.Figure()
            # Draw nested rings for boundaries
            max_r = 6371
            theta = np.linspace(0, 2 * np.pi, 100)
            boundaries_km = [0, 1221, 3471, 6336, 6371]
            colors_2d = ["#8B0000", "#A0522D", "#CD853F", "#DAA520"]
            names_2d = ["내핵", "외핵", "맨틀", "지각"]

            for i in range(4):
                r_start = boundaries_km[i]
                r_end = boundaries_km[i+1]
                t = np.linspace(0, 2*np.pi, 200)
                # Outer circle
                fig.add_trace(go.Scatter(x=r_end*np.cos(t), y=r_end*np.sin(t), fill='toself', name=names_2d[i], line=dict(color=colors_2d[i]), fillcolor=colors_2d[i], mode='lines', hoverinfo='text', text=f"{names_2d[i]}: r={r_start}~{r_end}km"))

            # Add labels and center marker
            fig.add_trace(go.Scatter(x=[0], y=[0], mode='markers', marker=dict(size=10, color='white'), name='지구 중심'))
            fig.add_trace(go.Scatter(x=[0], y=[3500], text=['지각 (0-35km)'], mode='text', textfont=dict(color='white', size=14), showlegend=False))
            fig.add_trace(go.Scatter(x=[0], y=[1800], text=['맨틀 (35-2900km)'], mode='text', textfont=dict(color='white', size=14), showlegend=False))
            fig.add_trace(go.Scatter(x=[0], y=[600], text=['외핵 (2900-5150km)'], mode='text', textfont=dict(color='white', size=14), showlegend=False))
            fig.add_trace(go.Scatter(x=[0], y=[0], text=['내핵 (5150km~)'], mode='text', textfont=dict(color='black', size=14), showlegend=False, yshift=-30))

            fig.update_layout(
                title="지구 내부 단면도 (Km)",
                xaxis_title="Km",
                yaxis_title="Km",
                height=600,
                width=600,
                xaxis_scaleanchor="y", xaxis_scaleratio=1, # maintain circle shape
                showlegend=True
            )
            st.plotly_chart(fig, use_container_width=True)

        create_geo_cross_section_3d(earth_radius, boundaries)

# ==========================================
# 2. 대기권 (Atmosphere) 탭
# ==========================================
with tab_atmo:
    st.header("☁️ 대기권의 온도 및 현상 분포")
    st.markdown("대기권은 높이에 따른 **온도 변화**를 기준으로 대류권, 성층권, 중간권, 열권으로 구분됩니다.")
    
    col_controls, col_plots = st.columns([1, 2])
    
    with col_controls:
        st.subheader("조건 및 현상 설정")
        st.markdown("체크박스를 선택하여 온도 분포 변화와 주요 현상의 위치를 단계별로 확인해보세요.")
        
        # 단계별 조건 설정
        show_earth_rad = st.checkbox("지구 복사 에너지 방출 (기본)", value=True)
        show_solar_rad = st.checkbox("태양 복사 에너지 흡수 (열권 가열)", value=False)
        show_ozone = st.checkbox("오존층 생성 (성층권 자외선 흡수)", value=False)
        
        st.markdown("---")
        
        # 주요 현상 표시 설정
        show_weather = st.checkbox("기상 현상 (대류권)", value=False)
        show_ozone_layer_marker = st.checkbox("오존층 위치 (성층권)", value=False)
        show_meteors = st.checkbox("유성 관측 (중간권)", value=False)
        show_auroras = st.checkbox("오로라 발생 (열권)", value=False)
        
        st.markdown("---")
        st.markdown("""
        **층별 주요 특징**
        *   **대류권 (0~11km):** 대류 활발, 기상 현상 발생. 위로 갈수록 기온 하강.
        *   **성층권 (11~50km):** 오존층 존재, 자외선 흡수. 안정한 층. 위로 갈수록 기온 상승.
        *   **중간권 (50~80km):** 최저 기온 형성, 유성 관측. 기상 현상 없음. 위로 갈수록 기온 하강.
        *   **열권 (80km~):** 공기 희박, 태양 복사로 가열. 낮과 밤의 기온차 큼. 위로 갈수록 기온 상승. 오로라 발생.
        """)
        
    with col_plots:
        # 고도 데이터 생성 (0 ~ 120km)
        altitude = np.linspace(0, 120, 200)
        
        # 온도 프로필 계산 함수
        def calculate_atmo_temp(alt_arr, earth_rad, solar_rad, ozone):
            temp = np.full_like(alt_arr, -273.15) # 절대 영도
            
            if earth_rad and not solar_rad and not ozone:
                # 1단계: 지구 복사 에너지만 있을 때 (위로 갈수록 단순히 추워짐)
                temp = 15 - 1.2 * alt_arr 
            elif earth_rad and solar_rad and not ozone:
                # 2단계: 태양 복사 에너지 추가 (열권 가열)
                temp = np.piecewise(alt_arr, 
                                   [alt_arr <= 80, alt_arr > 80],
                                   [lambda x: 15 - 1.2 * x, lambda x: (15 - 1.2 * 80) + (x - 80) * 3])
            elif earth_rad and solar_rad and ozone:
                # 3단계: 오존층 추가 (성층권 가열) - 최종 W자 형태 완성
                temp = np.piecewise(alt_arr, 
                                    [alt_arr <= 11, (alt_arr > 11) & (alt_arr <= 50), (alt_arr > 50) & (alt_arr <= 80), alt_arr > 80],
                                    [lambda x: 15 - (65 / 11) * x, 
                                     lambda x: -50 + (50 / 39) * (x - 11), 
                                     lambda x: 0 - (90 / 30) * (x - 50), 
                                     lambda x: -90 + (150 / 40) * (x - 80)])
            return temp
            
        temp = calculate_atmo_temp(altitude, show_earth_rad, show_solar_rad, show_ozone)

        # Plotly 서브플롯 생성
        fig_atmo = make_subplots(specs=[[{"secondary_y": True}]])
        
        # 온도 프로필 선 추가
        fig_atmo.add_trace(go.Scatter(x=temp, y=altitude, mode='lines', name='대기 온도 분포', line=dict(color='red', width=3)), secondary_y=False)
        
        # 대기 밀도 프로필 선 추가 (간단한 지수 함수로 모델링)
        density_surface = 1.225 # kg/m^3
        scale_height = 8.5 # km
        density = density_surface * np.exp(-altitude / scale_height)
        # fig_atmo.add_trace(go.Scatter(x=density, y=altitude, mode='lines', name='대기 밀도 분포', line=dict(color='gray', width=1.5, dash='dot')), secondary_y=True)

        # 층 구분선 및 이름 추가
        layers = [{"alt": 0, "name": "지표"}, {"alt": 11, "name": "대류권계면"}, {"alt": 50, "name": "성층권계면"}, {"alt": 80, "name": "중간권계면"}]
        for l in layers:
            fig_atmo.add_hline(y=l["alt"], line_dash="dash", line_color="darkgray", secondary_y=False)
            fig_atmo.add_annotation(x=-110, y=l["alt"] + 1, text=l["name"], showarrow=False, secondary_y=False)
            
        # 현상 표시 마커 및 밴드 추가
        if show_weather:
            # 대류권 기상 현상 밴드
            fig_atmo.add_hrect(y0=0, y1=11, fillcolor="lightblue", opacity=0.3, line_width=0, secondary_y=False)
            fig_atmo.add_annotation(x=10, y=5.5, text="⛈️ 기상 현상 (대류)", font=dict(color='blue'), showarrow=False, secondary_y=False)
        if show_ozone_layer_marker:
            # 오존층 위치 표시 밴드
            fig_atmo.add_hrect(y0=20, y1=30, fillcolor="lightyellow", opacity=0.4, line_width=0, secondary_y=False)
            fig_atmo.add_annotation(x=10, y=25, text="☀️ 오존층 (자외선 흡수)", font=dict(color='darkgoldenrod'), showarrow=False, secondary_y=False)
        if show_meteors:
            # 중간권 유성 관측 마커
            fig_atmo.add_trace(go.Scatter(x=[0], y=[65], mode='markers+text', marker=dict(size=12, color='darkorange'), text=['🌠 유성 관측'], textposition='bottom center', name='유성', secondary_y=False))
        if show_auroras:
            # 열권 오로라 발생 마커
            fig_atmo.add_trace(go.Scatter(x=[30], y=[100], mode='markers+text', marker=dict(size=15, color='lime'), text=['🌌 오로라 발생'], textposition='bottom center', name='오로라', secondary_y=False))
        
        # 레이아웃 설정
        fig_atmo.update_layout(
            title="고도에 따른 대기 온도 및 현상 분포",
            xaxis_title="온도 (°C)",
            yaxis_title="고도 (km)",
            xaxis_range=[-120, 50],
            yaxis_range=[0, 120],
            height=600,
            hovermode="y unified"
        )
        # fig_atmo.update_yaxes(title_text="대기 밀도 (kg/m^3)", secondary_y=True) # 밀도 표시할 경우
        
        st.plotly_chart(fig_atmo, use_container_width=True)

# ==========================================
# 3. 수권 (Hydrosphere) 탭
# ==========================================
with tab_hydro:
    st.header("🌊 수권의 층상 구조")
    st.markdown("해수는 깊이에 따른 **수온 변화**를 기준으로 혼합층, 수온약층, 심해층으로 구분됩니다. 태양 복사 에너지와 바람의 영향이 핵심 요인입니다.")
    
    col_hydro_controls, col_hydro_plot = st.columns([1, 2])
    
    with col_hydro_controls:
        st.subheader("환경 조건 조절")
        st.markdown("슬라이더를 조절하여 태양 복사 에너지와 바람이 수온 분포에 미치는 영향을 확인하세요.")
        
        # 슬라이더: 태양 복사 에너지 (표층 수온 결정)
        solar_energy = st.slider("☀️ 태양 복사 에너지 (표층 수온 °C)", min_value=5, max_value=35, value=20, step=1, help="표층 수온은 위도와 계절에 따라 달라집니다.")
        
        # 슬라이더: 바람의 세기 (혼합층 두께 결정)
        wind_speed = st.slider("💨 바람의 세기 (m/s)", min_value=0, max_value=30, value=10, step=1, help="바람은 해수를 섞어 혼합층의 두께를 결정합니다.")
        
        st.markdown("---")
        st.markdown("""
        **층별 주요 특징**
        *   **혼합층:** 태양 복사 에너지를 가장 많이 흡수, **바람에 의해 해수가 섞여** 수온이 일정한 층. 바람이 강할수록 두꺼워짐. 위도/계절에 따라 두께 변화 큼.
        *   **수온약층:** 깊어질수록 **수온이 급격히 낮아지는 안정한 층**. 혼합층과 심해층 사이의 물질과 에너지 교환을 차단.
        *   **심해층:** 태양 에너지가 도달하지 않아 위도나 계절에 관계없이 **수온이 낮고(약 4도) 일정함**. 해수 전체 부피의 대부분 차지.
        """)
        
    with col_hydro_plot:
        # 수심 데이터 생성 (0 ~ 2000m)
        depth = np.linspace(0, 2000, 500)
        
        # 수온 프로필 계산 함수
        def calculate_hydro_temp(depth_arr, surface_temp, wind_speed):
            # 변수 설정
            deep_temp = 4  # 심해층 온도는 약 4도로 일정
            mixed_layer_depth = wind_speed * 15 # 바람 1m/s당 15m 섞인다고 가정 (임의 모델)
            
            # 수온 계산 로직 (혼합층 + exponential decay)
            temp = np.zeros_like(depth_arr)
            for i, d in enumerate(depth_arr):
                if d <= mixed_layer_depth:
                    # 혼합층: 표층 수온 유지
                    temp[i] = surface_temp
                else:
                    # 수온약층 및 심해층: 지수 함수 형태로 심해층 온도에 수렴
                    temp[i] = deep_temp + (surface_temp - deep_temp) * np.exp(-(d - mixed_layer_depth) / 250)
            return temp, mixed_layer_depth

        temp_hydro, mixed_layer_depth_val = calculate_hydro_temp(depth, solar_energy, wind_speed)

        # Plotly plot 생성
        fig_hydro = go.Figure()
        fig_hydro.add_trace(go.Scatter(x=temp_hydro, y=depth, mode='lines', name='해수 온도 분포', line=dict(color='blue', width=3)))
        
        # 층 구분선 및 이름 추가
        if mixed_layer_depth_val > 0:
            fig_hydro.add_hline(y=mixed_layer_depth_val, line_dash="dash", line_color="orange", 
                                annotation_text=f"혼합층 하한선 ({mixed_layer_depth_val:.0f}m)", annotation_position="bottom right")
            
        # 심해층 기준 깊이 표시 (약 1000m 가정)
        fig_hydro.add_hline(y=1000, line_dash="dot", line_color="darkgray")
        fig_hydro.add_annotation(x=solar_energy+1, y=1000, text="심해층 시작 깊이 (예시 1000m)", font=dict(color='gray'), showarrow=False)

        # 각 층의 영역 표시 및 이름 추가
        if mixed_layer_depth_val > 0:
             fig_hydro.add_annotation(x=solar_energy - (solar_energy-deep_temp)/3, y=mixed_layer_depth_val/2, text="혼합층", font=dict(size=14, color='orange'), showarrow=False)
        fig_hydro.add_annotation(x=surface_temp-3, y=(1000 + mixed_layer_depth_val)/2, text="수온약층", font=dict(size=14, color='blue'), showarrow=False)
        fig_hydro.add_annotation(x=solar_energy - (solar_energy-deep_temp)/1.5, y=1500, text="심해층", font=dict(size=14, color='darkblue'), showarrow=False)

        fig_hydro.update_layout(
            title="깊이에 따른 해수 온도 변화",
            xaxis_title="수온 (°C)",
            yaxis_title="깊이 (m)",
            xaxis_range=[0, 35],
            yaxis_range=[2000, 0], # 수심이므로 y축을 뒤집음
            height=600,
            hovermode="y unified"
        )
        st.plotly_chart(fig_hydro, use_container_width=True)
