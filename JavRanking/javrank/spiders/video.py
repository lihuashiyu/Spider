#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
====================================================================================================
    ProjectName    ：  crawler  
    FileName       ：  video 
    CreateTime     ：  2026-12-20 17:03:25 
    Author         ：  lihuashiyu 
    Email          ：  lihuashiyu@github.com 
    PythonCompiler ：  3.12.10 
    IDE            ：  PyCharm 2024.3.6  
    Version        ：  1.0 
    Description    ：  文件描述 
====================================================================================================
"""

from json import loads
from typing import Any, Generator

from scrapy import Spider, Request
from scrapy.http.response import Response
from scrapy.utils.project import get_project_settings

from ..utils import logger
from ..items import MagnetItem, VideoInfoItem, CommentItem, Actor


# 视频信息爬虫
class VideoInfoSpider(Spider):
    name = "video-info"                                              # 爬虫名称
    allowed_domains = ["javranking.cc"]                              # 允许的域名，多个用逗号分隔
    start_urls = ["https://javranking.cc"]                           # 爬取的基本 url
    
    settings = get_project_settings()                                # 实例化设置
    meta = settings.get("USER_META")                                 # 匹配数据设置
    headers = settings.get("DEFAULT_REQUEST_HEADERS")                # 请求头
    json_id = settings.get(name="MAX_JSON", default=315)             # 最大编号
    
    def parse(self, response: Response):
        for json_id in range(self.json_id + 1):
        # for json_id in range(1):
            url = f"{self.start_urls[0]}/data/chunks/v-{json_id}.json"  # 拼接分页 url
            try:
                response = Request(url=url, callback=self.parse_json, dont_filter=True,
                                   meta=self.meta, headers=self.headers)
                yield response
            except Exception as e:
                logger.error(f"获取 {url} 的视频信息页面失败 ......")
            
    # 解析视频信息页面
    def parse_json(self, response: Response) -> Generator[VideoInfoItem, Any, None]:
        json_data = loads(response.text)                             # 解析 JSON 数据
        for value in json_data.values():
            video_info = ParseData.parse_video_info(value)
            yield video_info
        
        logger.info(f"获取 {response.url} 的视频信息页面成功 ......")
        
        
class ParseData:
    @staticmethod
    def parse_video_info(data: dict) -> VideoInfoItem:
        item = VideoInfoItem()
        
        item.id = data.get(FieldMapping.id, 0)                       # 视频 ID
        item.code = data.get(FieldMapping.code, "")                  # 视频番号
        item.cover = data.get(FieldMapping.cover, "")                # 封面
        item.preview = data.get(FieldMapping.preview, "")            # 视频地址
        
        title = data.get(FieldMapping.title, {})                          # 标题
        item.title.english = title.get(FieldMapping.title_english, "")    # 英文标题
        item.title.chinese = title.get(FieldMapping.title_chinese, "")    # 中文标题
        item.title.japanese = title.get(FieldMapping.title_japanese, "")  # 日文标题
        
        item.release = data.get(FieldMapping.release, "2029-12-31")  # 发布日期
        item.duration = data.get(FieldMapping.duration, 0)           # 视频时长（分钟）
        item.score = data.get(FieldMapping.score, 0)                 # 评分
        item.is_scope = 1 if data.get(FieldMapping.is_scope) == "censored" else 0   # 是否有码（0 表示有码，1 表示无码）
        item.thumbnail = data.get(FieldMapping.thumbnail, [])        # 缩略图
        
        director = data.get(FieldMapping.director, [])               # 导演
        item.director = director[0].get(FieldMapping.director_name, "") if director else ""
        
        actor = data.get(FieldMapping.actor, [])                     # 演员
        for a in actor:
            actor_item = Actor()
            actor_item.name = a.get(FieldMapping.actor_name, "")     # 演员日语名称
            actor_item.gender = "男" if a.get(FieldMapping.actor_gender, "") == "male" else "女"  # 演员性别
            actor_item.chinese_name = a.get(FieldMapping.actor_chinese_name, "")  # 演员中文名称
            actor_item.english_name = a.get(FieldMapping.actor_english_name, "")  # 演员英文名称
            item.actor.append(actor_item)
            
        item.label = data.get(FieldMapping.label, [])                # 视频标签
        
        magnet = data.get(FieldMapping.magnet, [])                   # 视频磁力
        billion = 1024 * 1024 * 1024                                 # 1 GB
        for m in magnet:
            magnet_item = MagnetItem()
            magnet_item.title = m.get(FieldMapping.magnet_title, "") # 磁力标题
            magnet_item.url = m.get(FieldMapping.magnet_url, "")     # 磁力链接
            size = m.get(FieldMapping.magnet_size, 0)                # 磁力大小
            magnet_item.size = f"{round(size / billion, 2)}GB"       # 磁力大小（GB）
            magnet_item.time = m.get(FieldMapping.magnet_time, "2029-12-31 00:00:00")    # 磁力时间
            magnet_item.is_subtitle = m.get(FieldMapping.magnet_is_subtitle, "")  # 是否字幕
            item.magnet.append(magnet_item)
        
        item.pikpak = data.get(FieldMapping.pikpak_magnet, "")           # PikPak 链接
        
        review = data.get(FieldMapping.review, {})                        # 评论
        review_chinese = ParseData.parse_comment(data_list=review.get(FieldMapping.review_chinese, []))    # 中文评论
        review_english = ParseData.parse_comment(data_list=review.get(FieldMapping.review_english, []))    # 英文评论
        item.review.chinese = review_chinese
        item.review.english = review_english
        
        return item
    
    # 解析视频评论
    @staticmethod
    def parse_comment(data_list: list[dict]) -> list[CommentItem]:
        review_items = []
        for data in data_list:
            review = CommentItem()
            
            review.id = data.get(FieldMapping.review_id, 0)          # 评论 ID
            review.user = data.get(FieldMapping.review_user, "")     # 用户 ID
            review.rating = data.get(FieldMapping.rating, 0)         # 评分
            review.like = data.get(FieldMapping.like, 0)             # 赞同数量
            review.date = data.get(FieldMapping.date, "2029-12-31 00:00:00")   # 评论时间
            review.content = data.get(FieldMapping.content, "")      # 评论
            review.url = data.get(FieldMapping.url, "")              # URL
        
            review_items.append(review)                              # 添加评论到列表
            
        return review_items
    

# 字段映射
class FieldMapping:
    id = "id"                                                        # 视频 ID
    code = "code"                                                    # 视频番号
    cover = "coverUrl"                                               # 封面图片 URL
    preview = "previewVideoUrl"                                      # 预览视频地址
    
    title = "title"                                                  # 标题
    title_english = "en"                                             # 英文标题
    title_chinese = "zh"                                             # 中文标题
    title_japanese = "ja"                                            # 日文标题
    
    release = "releaseDate"                                          # 发布日期
    duration = "durationMinutes"                                     # 视频时长（分钟）
    score = "score"                                                  # 评分
    is_scope = "scope"                                               # 是否有码（0 表示有码，1 表示无码）
    thumbnail = "previewImages"                                      # 缩略图
    
    director = "directors"                                           # 导演
    director_name = "name"                                           # 导演名称
    
    actor = "actors"                                                 # 演员
    actor_gender = "gender"                                          # 演员性别
    actor_name = "name"                                              # 演员名称
    actor_chinese_name = "zh"                                        # 中文名称
    actor_english_name = "en"                                        # 英文名称
    
    label = "categories"                                             # 视频标签
    
    magnet = "magnets"                                               # 视频磁力
    magnet_title = "title"                                           # 磁力标题
    magnet_url = "magnet"                                            # 磁力链接
    magnet_size = "size"                                             # 磁力大小
    magnet_time = "date"                                             # 磁力日期
    magnet_is_subtitle = "hasSub"                                    # 是否字幕
    
    pikpak_magnet = "verifiedPikpakMagnet"                           # PikPak 链接
    
    review = "reviews"                                               # 评论
    review_chinese = "zh"                                            # 中文评论
    review_english = "en"                                            # 英文评论
    review_id = "reviewId"                                           # 评论 ID
    review_user = "author"                                           # 用户 ID
    rating = "rating"                                                # 评分
    like = "likeCount"                                               # 赞同数量
    date = "date"                                                    # 评论时间
    content = "content"                                              # 评论
    url = "sourceUrl"                                                # URL
