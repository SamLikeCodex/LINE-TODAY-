import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self):
        self.movie_rankings_data = self._load_movie_rankings()
        self.demon_slayer_data = self._load_demon_slayer_data()
        self.gatao_data = self._load_gatao_data()
    
    def _load_movie_rankings(self):
        """載入電影聲量榜數據"""
        data = {
            'rank': list(range(1, 21)),
            'movie_name': [
                '劇場版「鬼滅之刃」無限城篇 第一章 猗窩座再襲',
                '角頭－鬥陣欸',
                '電影蠟筆小新：超華麗！灼熱的春日部舞者們',
                'F1電影',
                '辣媽辣妹2',
                '凶器',
                '脫線神探',
                '無名弒2',
                '近畿．禁忌',
                '即使，這份戀情今晚會從世上消失',
                '鬼．驅靈',
                '電影哆啦A夢：大雄的繪畫世界物語',
                '全知讀者視角',
                '壞蛋聯盟2',
                'ChaO，我代表人類跟人魚結婚了',
                '從那天起，眼淚是美味的',
                '岸邊露伴一動也不動 懺悔室',
                '我和我的殭屍女兒',
                '看不見的國家',
                '侏羅紀世界：重生'
            ],
            'rating': [9.5, 3.7, 9.9, 9.6, 9.1, 8.8, 6.1, 9.3, 8.9, 9.9, 9.0, 9.8, 8.0, 9.8, 8.0, 9.0, 9.7, 9.7, 6.2, 6.2],
            'genres': [
                '動作,冒險,動畫,奇幻,驚悚',
                '動作,犯罪',
                '動畫,喜劇,家庭,音樂',
                '劇情,運動',
                '喜劇,家庭,奇幻',
                '恐怖,懸疑,驚悚',
                '動作,喜劇,犯罪',
                '動作,喜劇,犯罪,驚悚',
                '動作,犯罪',
                '愛情',
                '恐怖',
                '冒險,動畫,喜劇,劇情,家庭,奇幻,驚悚',
                '動作,冒險,劇情,奇幻',
                '冒險,動畫,喜劇,犯罪,家庭',
                '動畫,愛情',
                '愛情,劇情',
                '劇情,奇幻,恐怖',
                '喜劇,科幻,驚悚',
                '紀錄',
                '動作,冒險,科幻,驚悚'
            ],
            'weeks': [3, 1, 1, 9, 1, 2, 1, 2, 1, 2, 2, 6, 5, 4, 1, 1, 2, 4, 11, 8],
            'status': ['-', 'NEW', 'NEW', '-', 'NEW', '-', 'NEW', '-', 'NEW', '-', '-', '-', '-', '-', 'NEW', 'NEW', '-', '-', '-', '-'],
            'comments': [335, 50, 24, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        }
        return data
    
    def _load_demon_slayer_data(self):
        """載入鬼滅之刃關鍵詞分析數據"""
        data = {
            'keyword': ['動畫/畫面', '打鬥/戰鬥', '感動', '經費', '回憶', '劇情'],
            'category': ['製作技術', '內容元素', '情感體驗', '製作水準', '敘事手法', '故事敘事'],
            'positive_sentiment': [98, 95, 99, 100, 65, 85],
            'negative_sentiment': [2, 5, 1, 0, 35, 15],
            'summary': [
                '壓倒性好評，被視為電影成功的基石。',
                '觀眾對戰鬥場景的編排與呈現給予極高評價。',
                '情感共鳴是核心驅動力，證明電影成功觸動觀眾。',
                '觀眾普遍認知並讚賞電影的高投入與精良製作。',
                '評價兩極，雖多數人接受，卻是潛在的爭議點。',
                '整體受肯定，但部分觀眾對節奏有微詞。'
            ]
        }
        return data
    
    def _load_gatao_data(self):
        """載入角頭批評主題數據"""
        data = {
            'theme': ['劇情混亂', '敘事脫節', '角色塑造不一致', '期望落空', '系列品質下降', '演員表現失望', '節奏問題'],
            'category': ['劇情問題', '敘事問題', '角色問題', '觀眾期待', '品牌問題', '表演問題', '技術問題'],
            'frequency': [25, 18, 15, 22, 20, 12, 10],
            'severity': [9.2, 8.5, 7.8, 8.9, 8.7, 7.2, 6.8],
            'sentiment_score': [1.2, 1.8, 2.3, 1.5, 1.9, 2.8, 3.2],
            'impact_score': [92, 85, 78, 89, 87, 72, 68],
            'description': [
                '觀眾普遍認為劇情支離破碎，缺乏邏輯連貫性',
                '故事敘述跳躍，觀眾難以跟上劇情發展',
                '角色行為前後矛盾，人物塑造缺乏一致性',
                '觀眾基於前作和明星陣容的高期待未能得到滿足',
                '與系列前作相比品質明顯下降，損害品牌形象',
                '部分演員表現未達觀眾期待，影響觀影體驗',
                '電影節奏掌控不佳，影響觀眾投入度'
            ]
        }
        return data
    
    def get_movie_rankings(self):
        """獲取電影排名數據"""
        return self.movie_rankings_data
    
    def get_demon_slayer_data(self):
        """獲取鬼滅之刃分析數據"""
        return self.demon_slayer_data
    
    def get_gatao_data(self):
        """獲取角頭分析數據"""
        return self.gatao_data
    
    def get_genre_distribution(self):
        """獲取電影類型分佈"""
        all_genres = []
        for genres_str in self.movie_rankings_data['genres']:
            if pd.notna(genres_str) and genres_str != '(尚無資料)':
                genres = genres_str.split(',')
                all_genres.extend([genre.strip() for genre in genres])
        
        genre_counts = {}
        for genre in all_genres:
            genre_counts[genre] = genre_counts.get(genre, 0) + 1
        
        # 排序並返回前10個類型
        sorted_genres = sorted(genre_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        
        return {
            'genre': [item[0] for item in sorted_genres],
            'count': [item[1] for item in sorted_genres]
        }
    
    def get_rating_statistics(self):
        """獲取評分統計數據"""
        ratings = self.movie_rankings_data['rating']
        return {
            'mean': np.mean(ratings),
            'median': np.median(ratings),
            'std': np.std(ratings),
            'min': np.min(ratings),
            'max': np.max(ratings),
            'high_rated_count': len([r for r in ratings if r >= 8]),
            'low_rated_count': len([r for r in ratings if r < 5])
        }
