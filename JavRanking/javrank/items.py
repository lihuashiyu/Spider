# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

from dataclasses import dataclass, field
from typing import Optional, List


@dataclass
class TypeRanking:
    type: Optional[str] = ""                                         # 类别
    ranking: Optional[int] = 0                                       # 排名
    resource: Optional[str] = ""                                     # 来源


@dataclass
class Actor:
    name: Optional[str] = ""                                         # 演员名称
    gender: Optional[str] = "未知"                                   # 演员性别
    chinese_name: Optional[str] = ""                                 # 演员中文名
    english_name: Optional[str] = ""                                 # 演员英文名

@dataclass
class Lable:
    name: Optional[str] = ""                                         # 演员名称
    url: Optional[str] = "未知"                                      # 演员性别
    

@dataclass
class ThumbnailPictureUrl:
    id: Optional[int] = 0                                            # 缩略图 ID
    url: Optional[str] = ""                                          # 缩略图 URL
    

@dataclass
class MagnetUrl:
    id: Optional[int] = 0                                            # 磁力链接 ID
    name: Optional[str] = ""                                         # 磁力链接名称
    url: Optional[str] = ""                                          # 磁力链接
    size: Optional[str] = "0GB"                                      # 磁力链接大小
    clarity: Optional[str] = "unknown"                               # 磁力链接清晰度
    is_subtitle: Optional[int] = 0                                   # 是否字幕
    picpak_url: Optional[str] = ""                                   # 磁力链接图片 URL


@dataclass
class CommentItem:
    id: Optional[int] = 0                                            # 评论 ID
    user: Optional[str] = None                                       # 用户 ID
    content: Optional[str] = ""                                      # 评论
    date: Optional[str] = "1970-01-01"                               # 评论时间
    rating: Optional[float] = 0.0                                    # 评分
    like: Optional[int] = 0                                          # 赞同数量
    url: Optional[str] = ""                                          # 评论 URL

    
@dataclass
class RankInfoItem:
    code: Optional[str] = ""                                         # 视频番号
    url: Optional[str] = ""                                          # 视频地址
    description: Optional[str] = ""                                  # 视频描述
    station_ranking: int = 0                                         # 站点排名
    type_ranking: List[TypeRanking] = field(default_factory=list)    # 不同类型排名
    score: int = 0                                                   # 评分
    actor: List[Actor] = field(default_factory=list)                 # 演员
    distributor: str = "未知"                                        # 发行商
    director: str = "未知"                                           # 导演
    release_date: Optional[str] = "2029-12-31"                       # 发布日期，表中为 varchar(16)
    length: Optional[int] = 0                                        # 视频长度
    label: List[Lable] = field(default_factory=list)                 # 视频标签
    cover_url: str = ""                                              # 封面图片 URL
    thumbnail: List[ThumbnailPictureUrl] = field(default_factory=list)    # 缩略图
    magnet: List[MagnetUrl] = field(default_factory=list)            # 视频磁力
    comment: List[CommentItem] = field(default_factory=list)         # 评论


@dataclass
class TitleItem:
    japanese: str = field(default="")                                # 日文标题
    chinese: str = field(default="")                                 # 中文标题
    english: str = field(default="")                                 # 英文标题


@dataclass
class MagnetItem:
    title: str = field(default="")                                   # 磁力标题
    url: str = field(default="")                                     # 磁力链接
    size: str = field(default="0GB")                                 # 磁力大小
    time: str = field(default="1970-01-01 00:00:00")                 # 磁力时间
    is_subtitle: int = field(default=0)                              # 是否字幕


@dataclass
class ReviewItem:
    chinese: List[CommentItem] = field(default_factory=list)         # 中文评论
    english: List[CommentItem] = field(default_factory=list)         # 英文评论
    
    
@dataclass
class VideoInfoItem:
    id: int = field(default=0)                                       # 视频 ID
    code: str = field(default="")                                    # 视频番号
    cover: str = field(default="")                                   # 封面图片 URL
    preview: str = field(default="")                                 # 预览视频地址
    title: TitleItem = field(default_factory=TitleItem)              # 标题
    release: str = field(default="2029-12-31")                       # 发布日期
    duration: int = field(default=0)                                 # 视频时长（分钟）
    score: int = field(default=0)                                    # 评分
    is_scope: int = field(default=0)                                 # 是否有码
    thumbnail: List[str] = field(default_factory=list)               # 缩略图 URL
    director: str = field(default="")                                # 导演
    actor: List[Actor] = field(default_factory=list)                 # 演员
    label: List[str] = field(default_factory=list)                   # 视频标签
    magnet: List[MagnetItem] = field(default_factory=list)           # 视频磁力
    pikpak: str = field(default="")                                  # PikPak 链接
    review: ReviewItem = field(default_factory=ReviewItem)           # 评论
