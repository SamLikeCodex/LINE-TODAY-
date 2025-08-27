import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from data_processor import DataProcessor

# 設定頁面配置
st.set_page_config(
    page_title="LINE電影聲量榜數據分析儀表板",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 初始化數據處理器
@st.cache_data
def load_data():
    return DataProcessor()

def main():
    # 標題和描述
    st.title("🎬 LINE TODAY 電影聲量榜數據分析儀表板")
    st.markdown("**分析期間：2024年8月18日 - 8月24日**")
    
    # 側邊欄選項
    st.sidebar.title("📊 視覺化選項")
    visualization_type = st.sidebar.selectbox(
        "選擇分析類型",
        ["電影聲量榜總覽", "鬼滅之刃關鍵詞分析", "角頭批評主題分析", "綜合比較"]
    )
    
    # 載入數據
    data_processor = load_data()
    
    if visualization_type == "電影聲量榜總覽":
        show_movie_rankings(data_processor)
    elif visualization_type == "鬼滅之刃關鍵詞分析":
        show_demon_slayer_analysis(data_processor)
    elif visualization_type == "角頭批評主題分析":
        show_gatao_analysis(data_processor)
    else:
        show_comprehensive_analysis(data_processor)

def show_movie_rankings(data_processor):
    st.header("📈 LINE TODAY 電影聲量榜數據總覽")
    
    # 獲取電影排名數據
    movie_data = data_processor.get_movie_rankings()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("電影評分排行榜")
        # 創建橫向條形圖
        fig_bar = go.Figure()
        
        # 根據評分設定顏色
        colors = ['#ff4444' if score < 5 else '#ffa500' if score < 7 else '#44ff44' 
                 for score in movie_data['rating']]
        
        fig_bar.add_trace(go.Bar(
            y=movie_data['movie_name'],
            x=movie_data['rating'],
            orientation='h',
            marker_color=colors,
            text=movie_data['rating'],
            textposition='auto',
            hovertemplate='<b>%{y}</b><br>評分: %{x}/10<br>排名: %{customdata}<extra></extra>',
            customdata=movie_data['rank']
        ))
        
        fig_bar.update_layout(
            title="電影評分分佈（按聲量排名順序）",
            xaxis_title="用戶評分 (/10)",
            yaxis_title="電影名稱",
            height=600,
            yaxis={'categoryorder': 'array', 'categoryarray': movie_data['movie_name'][::-1]}
        )
        
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        st.subheader("評分 vs 留言數量散點圖")
        # 創建散點圖
        fig_scatter = go.Figure()
        
        # 根據上映週數設定大小
        sizes = [max(20, week * 5) for week in movie_data['weeks']]
        
        fig_scatter.add_trace(go.Scatter(
            x=movie_data['rating'],
            y=movie_data['comments'],
            mode='markers',
            marker=dict(
                size=sizes,
                color=movie_data['rank'],
                colorscale='RdYlBu_r',
                showscale=True,
                colorbar=dict(title="聲量排名"),
                opacity=0.7
            ),
            text=movie_data['movie_name'],
            hovertemplate='<b>%{text}</b><br>評分: %{x}/10<br>留言數: %{y}<br>排名: %{marker.color}<extra></extra>'
        ))
        
        fig_scatter.update_layout(
            title="評分與互動度關係分析",
            xaxis_title="用戶評分 (/10)",
            yaxis_title="留言數量",
            height=600
        )
        
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    # 類型分佈餅圖
    st.subheader("電影類型分佈")
    genre_data = data_processor.get_genre_distribution()
    
    fig_pie = go.Figure()
    fig_pie.add_trace(go.Pie(
        labels=genre_data['genre'],
        values=genre_data['count'],
        hole=0.4,
        textinfo='label+percent',
        hovertemplate='<b>%{label}</b><br>數量: %{value}<br>佔比: %{percent}<extra></extra>'
    ))
    
    fig_pie.update_layout(
        title="榜單電影類型分佈",
        height=400
    )
    
    st.plotly_chart(fig_pie, use_container_width=True)

def show_demon_slayer_analysis(data_processor):
    st.header("⚔️ 《鬼滅之刃》關鍵詞頻率與情感關聯分析")
    
    # 獲取鬼滅之刃數據
    demon_slayer_data = data_processor.get_demon_slayer_data()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("情感關聯雷達圖")
        # 創建雷達圖
        fig_radar = go.Figure()
        
        # 正面情感
        fig_radar.add_trace(go.Scatterpolar(
            r=demon_slayer_data['positive_sentiment'],
            theta=demon_slayer_data['keyword'],
            fill='toself',
            name='正面情感關聯度',
            line_color='#44ff44',
            fillcolor='rgba(68, 255, 68, 0.3)'
        ))
        
        # 負面情感
        fig_radar.add_trace(go.Scatterpolar(
            r=demon_slayer_data['negative_sentiment'],
            theta=demon_slayer_data['keyword'],
            fill='toself',
            name='負面/中性情感關聯度',
            line_color='#ff4444',
            fillcolor='rgba(255, 68, 68, 0.3)'
        ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=True,
            title="關鍵詞情感極性分析",
            height=500
        )
        
        st.plotly_chart(fig_radar, use_container_width=True)
    
    with col2:
        st.subheader("關鍵詞類別分析")
        # 創建堆疊條形圖
        fig_stacked = go.Figure()
        
        fig_stacked.add_trace(go.Bar(
            name='正面情感',
            x=demon_slayer_data['keyword'],
            y=demon_slayer_data['positive_sentiment'],
            marker_color='#44ff44'
        ))
        
        fig_stacked.add_trace(go.Bar(
            name='負面/中性情感',
            x=demon_slayer_data['keyword'],
            y=demon_slayer_data['negative_sentiment'],
            marker_color='#ff4444'
        ))
        
        fig_stacked.update_layout(
            barmode='stack',
            title="關鍵詞情感分佈堆疊圖",
            xaxis_title="關鍵詞",
            yaxis_title="情感關聯度 (%)",
            height=500,
            xaxis_tickangle=-45
        )
        
        st.plotly_chart(fig_stacked, use_container_width=True)
    
    # 詳細分析表格
    st.subheader("詳細關鍵詞分析")
    df_demon_slayer = pd.DataFrame(demon_slayer_data)
    df_demon_slayer['主導情感'] = df_demon_slayer.apply(
        lambda row: '正面' if row['positive_sentiment'] > row['negative_sentiment'] else '負面/中性', axis=1
    )
    df_demon_slayer['情感強度差異'] = abs(df_demon_slayer['positive_sentiment'] - df_demon_slayer['negative_sentiment'])
    
    st.dataframe(
        df_demon_slayer[['keyword', 'category', 'positive_sentiment', 'negative_sentiment', '主導情感', '情感強度差異', 'summary']],
        column_config={
            'keyword': '關鍵詞',
            'category': '詞彙類別',
            'positive_sentiment': st.column_config.ProgressColumn('正面情感 (%)', min_value=0, max_value=100),
            'negative_sentiment': st.column_config.ProgressColumn('負面情感 (%)', min_value=0, max_value=100),
            '情感強度差異': st.column_config.ProgressColumn('情感強度差異', min_value=0, max_value=100),
            'summary': '分析摘要'
        },
        use_container_width=True
    )

def show_gatao_analysis(data_processor):
    st.header("🎭 《角頭－鬥陣欸》核心批評主題與關鍵詞頻率")
    
    # 獲取角頭數據
    gatao_data = data_processor.get_gatao_data()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("批評主題氣泡圖")
        # 創建氣泡圖
        fig_bubble = go.Figure()
        
        fig_bubble.add_trace(go.Scatter(
            x=gatao_data['frequency'],
            y=gatao_data['severity'],
            mode='markers',
            marker=dict(
                size=gatao_data['impact_score'],
                color=gatao_data['sentiment_score'],
                colorscale='Reds',
                showscale=True,
                colorbar=dict(title="負面程度"),
                opacity=0.7,
                sizemode='diameter',
                sizeref=2.*max(gatao_data['impact_score'])/(50.**2),
                sizemin=10
            ),
            text=gatao_data['theme'],
            hovertemplate='<b>%{text}</b><br>出現頻率: %{x}<br>嚴重程度: %{y}<br>影響分數: %{marker.size}<extra></extra>'
        ))
        
        fig_bubble.update_layout(
            title="批評主題影響力分析",
            xaxis_title="關鍵詞出現頻率",
            yaxis_title="批評嚴重程度",
            height=500
        )
        
        st.plotly_chart(fig_bubble, use_container_width=True)
    
    with col2:
        st.subheader("負面關鍵詞頻率")
        # 創建條形圖
        fig_bar = go.Figure()
        
        # 按頻率排序
        sorted_data = sorted(zip(gatao_data['theme'], gatao_data['frequency']), 
                           key=lambda x: x[1], reverse=True)
        themes, frequencies = zip(*sorted_data)
        
        fig_bar.add_trace(go.Bar(
            x=list(frequencies),
            y=list(themes),
            orientation='h',
            marker_color='#ff6b6b',
            hovertemplate='<b>%{y}</b><br>頻率: %{x}<extra></extra>'
        ))
        
        fig_bar.update_layout(
            title="負面關鍵詞出現頻率排行",
            xaxis_title="出現頻率",
            yaxis_title="批評主題",
            height=500,
            yaxis={'categoryorder': 'array', 'categoryarray': list(themes)[::-1]}
        )
        
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # 詳細批評分析
    st.subheader("詳細批評主題分析")
    df_gatao = pd.DataFrame(gatao_data)
    df_gatao['風險等級'] = df_gatao['severity'].apply(
        lambda x: '高風險' if x > 8 else '中風險' if x > 5 else '低風險'
    )
    
    st.dataframe(
        df_gatao[['theme', 'category', 'frequency', 'severity', 'impact_score', '風險等級', 'description']],
        column_config={
            'theme': '批評主題',
            'category': '類別',
            'frequency': st.column_config.NumberColumn('頻率', min_value=0),
            'severity': st.column_config.ProgressColumn('嚴重程度', min_value=0, max_value=10),
            'impact_score': st.column_config.ProgressColumn('影響分數', min_value=0, max_value=100),
            'description': '詳細描述'
        },
        use_container_width=True
    )

def show_comprehensive_analysis(data_processor):
    st.header("📊 綜合比較分析")
    
    # 獲取所有數據進行比較
    movie_data = data_processor.get_movie_rankings()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("成功 vs 失敗案例對比")
        
        # 選取鬼滅之刃和角頭進行對比
        comparison_data = {
            '電影': ['鬼滅之刃 無限城篇', '角頭－鬥陣欸'],
            '聲量排名': [1, 2],
            '用戶評分': [9.5, 3.7],
            '留言數': [335, 50],
            '評價極性': ['極度正面', '極度負面']
        }
        
        fig_comparison = go.Figure()
        
        # 評分對比
        fig_comparison.add_trace(go.Bar(
            name='用戶評分',
            x=comparison_data['電影'],
            y=comparison_data['用戶評分'],
            marker_color=['#44ff44', '#ff4444'],
            yaxis='y',
            offsetgroup=1
        ))
        
        # 留言數對比（使用第二個y軸）
        fig_comparison.add_trace(go.Bar(
            name='留言數',
            x=comparison_data['電影'],
            y=comparison_data['留言數'],
            marker_color=['#4488ff', '#ff8844'],
            yaxis='y2',
            offsetgroup=2
        ))
        
        fig_comparison.update_layout(
            title="成功與失敗案例關鍵指標對比",
            xaxis_title="電影",
            yaxis=dict(title="用戶評分", side="left"),
            yaxis2=dict(title="留言數", side="right", overlaying="y"),
            height=400,
            barmode='group'
        )
        
        st.plotly_chart(fig_comparison, use_container_width=True)
    
    with col2:
        st.subheader("評分分佈統計")
        
        # 評分區間統計
        rating_ranges = ['0-3分', '3-5分', '5-7分', '7-9分', '9-10分']
        rating_counts = [
            len([r for r in movie_data['rating'] if 0 <= r < 3]),
            len([r for r in movie_data['rating'] if 3 <= r < 5]),
            len([r for r in movie_data['rating'] if 5 <= r < 7]),
            len([r for r in movie_data['rating'] if 7 <= r < 9]),
            len([r for r in movie_data['rating'] if 9 <= r <= 10])
        ]
        
        fig_dist = go.Figure()
        fig_dist.add_trace(go.Bar(
            x=rating_ranges,
            y=rating_counts,
            marker_color=['#ff4444', '#ff8844', '#ffaa44', '#88ff44', '#44ff44'],
            hovertemplate='<b>%{x}</b><br>電影數量: %{y}<extra></extra>'
        ))
        
        fig_dist.update_layout(
            title="電影評分區間分佈",
            xaxis_title="評分區間",
            yaxis_title="電影數量",
            height=400
        )
        
        st.plotly_chart(fig_dist, use_container_width=True)
    
    # 市場洞察
    st.subheader("🔍 市場洞察總結")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="平均評分",
            value=f"{np.mean(movie_data['rating']):.1f}",
            delta=f"中位數: {np.median(movie_data['rating']):.1f}"
        )
    
    with col2:
        high_rated = len([r for r in movie_data['rating'] if r >= 8])
        st.metric(
            label="高分電影 (≥8分)",
            value=f"{high_rated} 部",
            delta=f"佔比: {high_rated/len(movie_data['rating'])*100:.1f}%"
        )
    
    with col3:
        low_rated = len([r for r in movie_data['rating'] if r < 5])
        st.metric(
            label="低分電影 (<5分)",
            value=f"{low_rated} 部",
            delta=f"佔比: {low_rated/len(movie_data['rating'])*100:.1f}%"
        )
    
    # 關鍵發現
    st.subheader("📋 關鍵發現")
    st.markdown("""
    #### 市場兩極化現象
    - **聲量與品質脫鉤**：《角頭－鬥陣欸》雖然聲量排名第2，但用戶評分僅3.7分
    - **品質決定口碑**：《鬼滅之刃》以頂級製作品質獲得9.5高分和335+留言
    
    #### 成功因素分析
    - **視覺效果**：高品質動畫和特效是正面評價的關鍵驅動力
    - **情感共鳴**：能夠觸動觀眾情感的作品更容易獲得好評
    - **IP 品牌力**：知名IP雖然能帶來初期關注，但品質不佳會導致反效果
    
    #### 風險警示
    - **期望管理**：強勢行銷若未能配合相應品質，將導致觀眾期望落空
    - **口碑發酵**：負面評價在社交媒體時代傳播速度極快，影響長期表現
    """)

if __name__ == "__main__":
    main()
