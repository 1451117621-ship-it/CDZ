# coding:utf-8
import random
from datetime import datetime
from sqlalchemy import text,TIMESTAMP

from api.models.models import Base_model
from api.exts import db
from sqlalchemy.dialects.mysql import DOUBLE,LONGTEXT
class yonghu(Base_model):
    __doc__ = u'''yonghu'''
    __tablename__ = 'yonghu'

    __loginUser__='zhanghao'


    __authTables__={}
    __authPeople__='是'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    zhanghao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='账号' )
    mima=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='密码' )
    xingming=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='姓名' )
    xingbie=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='性别' )
    shouji=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='手机' )
    chepaihao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='车牌号' )
    touxiang=db.Column( db.Text,  nullable=True, unique=False,comment='头像' )
    sfsh=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='是否审核' )
    shhf=db.Column( db.Text,  nullable=True, unique=False,comment='审核回复' )

class chat(Base_model):
    __doc__ = u'''chat'''
    __tablename__ = 'chat'



    __authTables__={}
    __foreEndListAuth__='是'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, nullable=False, unique=False,comment='用户id' )
    adminid=db.Column( db.BigInteger, nullable=False, unique=False,comment='管理员id' )
    ask=db.Column( db.Text,  nullable=True, unique=False,comment='提问' )
    reply=db.Column( db.Text,  nullable=True, unique=False,comment='回复' )
    isreply=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='是否回复' )
    isread=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='已读/未读(1:已读,0:未读)' )
    uname=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='用户头像' )
    uimage=db.Column( db.Text,  nullable=True, unique=False,comment='用户名' )
    type=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='内容类型(1:文本,2:图片,3:视频,4:文件,5:表情)' )

class chongdianchangshi(Base_model):
    __doc__ = u'''chongdianchangshi'''
    __tablename__ = 'chongdianchangshi'



    __authTables__={}

    __authPeople__='否'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    biaoti=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='标题' )
    fengmian=db.Column( db.Text,  nullable=True, unique=False,comment='封面' )
    shipin=db.Column( db.Text,  nullable=True, unique=False,comment='视频' )
    xiangqingjieshao=db.Column( db.Text,  nullable=True, unique=False,comment='详情介绍' )
    faburiqi=db.Column( db.Date,  nullable=True, unique=False,comment='发布日期' )
    thumbsupnum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='赞' )
    crazilynum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='踩' )
    clicktime=db.Column( db.DateTime,  nullable=True, unique=False,comment='最近点击时间'  )
    clicknum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='点击次数' )
    discussnum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='评论数' )
    storeupnum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='收藏数' )

class chongdianzhuang(Base_model):
    __doc__ = u'''chongdianzhuang'''
    __tablename__ = 'chongdianzhuang'



    __authTables__={}

    __authPeople__='否'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    dianzhuangbianhao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='电桩编号' )
    chongdianzhuangleibie=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电桩类别' )
    tupian=db.Column( db.Text,  nullable=True, unique=False,comment='图片' )
    chongdiandianya=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电电压' )
    chongdiandianliu=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电电流' )
    xiaoshidanjia=db.Column( db.Float,default=0,  nullable=True, unique=False,comment='小时单价' )
    gonglv=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='功率' )
    chongdiansudu=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电速度' )
    dianliang=db.Column( db.Float,default=0,  nullable=True, unique=False,comment='电量' )
    zhuangtai=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='状态' )
    zhuyishixiang=db.Column( db.Text,  nullable=True, unique=False,comment='注意事项' )
    weizhi=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='位置' )
    xiangxijieshao=db.Column( db.Text,  nullable=True, unique=False,comment='详细介绍' )
    clicktime=db.Column( db.DateTime,  nullable=True, unique=False,comment='最近点击时间'  )
    clicknum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='点击次数' )
    storeupnum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='收藏数' )

class chongdianzhuangbaoxiu(Base_model):
    __doc__ = u'''chongdianzhuangbaoxiu'''
    __tablename__ = 'chongdianzhuangbaoxiu'



    __authTables__={'zhanghao':'yonghu',}

    __authPeople__='否'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    dianzhuangbianhao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='电桩编号' )
    chongdianzhuangleibie=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电桩类别' )
    tupian=db.Column( db.Text,  nullable=True, unique=False,comment='图片' )
    baoxiuxiangqing=db.Column( db.Text,  nullable=True, unique=False,comment='报修详情' )
    baoxiuriqi=db.Column( db.Date,  nullable=True, unique=False,comment='报修日期' )
    zhanghao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='账号' )
    xingming=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='姓名' )
    shouji=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='手机' )
    sfsh=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='是否审核' )
    shhf=db.Column( db.Text,  nullable=True, unique=False,comment='审核回复' )

class chongdianzhuangdingdan(Base_model):
    __doc__ = u'''chongdianzhuangdingdan'''
    __tablename__ = 'chongdianzhuangdingdan'



    __authTables__={'zhanghao':'yonghu',}

    __authPeople__='否'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    dingdanbianhao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='订单编号' )
    dianzhuangbianhao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='电桩编号' )
    chongdianzhuangleibie=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电桩类别' )
    tupian=db.Column( db.Text,  nullable=True, unique=False,comment='图片' )
    kaishishijian=db.Column( db.DateTime,  nullable=True, unique=False,comment='开始时间'  )
    wanchengshijian=db.Column( db.DateTime,  nullable=True, unique=False,comment='完成时间'  )
    xiaoshidanjia=db.Column( db.Float,default=0,  nullable=True, unique=False,comment='小时单价' )
    chongdianshizhang=db.Column( db.Float,default=0,  nullable=True, unique=False,comment='充电时长' )
    yingfujine=db.Column( db.Float,default=0,  nullable=True, unique=False,comment='应付金额' )
    zhanghao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='账号' )
    xingming=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='姓名' )
    chepaihao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='车牌号' )
    crossuserid=db.Column( db.BigInteger, nullable=False, unique=False,comment='跨表用户id' )
    crossrefid=db.Column( db.BigInteger, nullable=False, unique=False,comment='跨表主键id' )
    ispay=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='是否支付' )

class chongdianzhuangleibie(Base_model):
    __doc__ = u'''chongdianzhuangleibie'''
    __tablename__ = 'chongdianzhuangleibie'



    __authTables__={}

    __authPeople__='否'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    chongdianzhuangleibie=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电桩类别' )

class storeup(Base_model):
    __doc__ = u'''storeup'''
    __tablename__ = 'storeup'



    __authTables__={}
    __authSeparate__='是'
    __foreEndListAuth__='是'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, nullable=False, unique=False,comment='用户id' )
    refid=db.Column( db.BigInteger, nullable=False, unique=False,comment='商品id' )
    tablename=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='表名' )
    name=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='名称' )
    picture=db.Column( db.Text,  nullable=True, unique=False,comment='图片' )
    type=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='类型' )
    inteltype=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='推荐类型' )
    remark=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='备注' )

class xinnengyuangonggao(Base_model):
    __doc__ = u'''xinnengyuangonggao'''
    __tablename__ = 'xinnengyuangonggao'



    __authTables__={}

    __authPeople__='否'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    biaoti=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='标题' )
    jianjie=db.Column( db.Text,  nullable=True, unique=False,comment='简介' )
    fabushijian=db.Column( db.Date,  nullable=True, unique=False,comment='发布时间' )
    fengmian=db.Column( db.Text,  nullable=True, unique=False,comment='封面' )
    neirong=db.Column( db.Text,  nullable=True, unique=False,comment='内容' )
    clicknum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='点击次数' )
    storeupnum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='收藏数' )

class yuyuechongdian(Base_model):
    __doc__ = u'''yuyuechongdian'''
    __tablename__ = 'yuyuechongdian'



    __authTables__={'zhanghao':'yonghu',}

    __authPeople__='否'
    __authSeparate__='否'
    __thumbsUp__='否'
    __intelRecom__='否'
    __browseClick__='否'
    __foreEndListAuth__='否'
    __foreEndList__='否'
    __isAdmin__='否'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    dingdanbianhao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='订单编号' )
    dianzhuangbianhao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='电桩编号' )
    chongdianzhuangleibie=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='充电桩类别' )
    tupian=db.Column( db.Text,  nullable=True, unique=False,comment='图片' )
    xiaoshidanjia=db.Column( db.Float,default=0,  nullable=True, unique=False,comment='小时单价' )
    yuyueshijian=db.Column( db.DateTime,  nullable=True, unique=False,comment='预约时间'  )
    zhanghao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='账号' )
    xingming=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='姓名' )
    chepaihao=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='车牌号' )
    sfsh=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='是否审核' )
    shhf=db.Column( db.Text,  nullable=True, unique=False,comment='审核回复' )

class discusschongdianchangshi(Base_model):
    __doc__ = u'''discusschongdianchangshi'''
    __tablename__ = 'discusschongdianchangshi'



    __authTables__={}
    __hasMessage__='是'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    refid=db.Column( db.BigInteger, nullable=False, unique=False,comment='关联表id' )
    userid=db.Column( db.BigInteger, nullable=False, unique=False,comment='用户id' )
    avatarurl=db.Column( db.Text,  nullable=True, unique=False,comment='头像' )
    nickname=db.Column( db.VARCHAR(255), nullable=False,unique=False,comment='用户名' )
    content=db.Column( db.Text,  nullable=True, unique=False,comment='评论内容' )
    reply=db.Column( db.Text,  nullable=True, unique=False,comment='回复内容' )
    thumbsupnum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='赞' )
    crazilynum=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='踩' )
    istop=db.Column( db.Integer,default=0,  nullable=True, unique=False,comment='置顶(1:置顶,0:非置顶)' )
    tuserids=db.Column( db.Text,  nullable=True, unique=False,comment='赞用户ids' )
    cuserids=db.Column( db.Text,  nullable=True, unique=False,comment='踩用户ids' )
