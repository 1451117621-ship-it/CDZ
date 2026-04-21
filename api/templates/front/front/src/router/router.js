import VueRouter from 'vue-router'
//引入组件
import Index from '../pages'
import Home from '../pages/home/home'
import Login from '../pages/login/login'
import Register from '../pages/register/register'
import Center from '../pages/center/center'
import Storeup from '../pages/storeup/list'
import payList from '../pages/pay'

import yonghuList from '../pages/yonghu/list'
import yonghuDetail from '../pages/yonghu/detail'
import yonghuAdd from '../pages/yonghu/add'
import chongdianzhuangleibieList from '../pages/chongdianzhuangleibie/list'
import chongdianzhuangleibieDetail from '../pages/chongdianzhuangleibie/detail'
import chongdianzhuangleibieAdd from '../pages/chongdianzhuangleibie/add'
import chongdianzhuangList from '../pages/chongdianzhuang/list'
import chongdianzhuangDetail from '../pages/chongdianzhuang/detail'
import chongdianzhuangAdd from '../pages/chongdianzhuang/add'
import yuyuechongdianList from '../pages/yuyuechongdian/list'
import yuyuechongdianDetail from '../pages/yuyuechongdian/detail'
import yuyuechongdianAdd from '../pages/yuyuechongdian/add'
import chongdianzhuangdingdanList from '../pages/chongdianzhuangdingdan/list'
import chongdianzhuangdingdanDetail from '../pages/chongdianzhuangdingdan/detail'
import chongdianzhuangdingdanAdd from '../pages/chongdianzhuangdingdan/add'
import chongdianzhuangbaoxiuList from '../pages/chongdianzhuangbaoxiu/list'
import chongdianzhuangbaoxiuDetail from '../pages/chongdianzhuangbaoxiu/detail'
import chongdianzhuangbaoxiuAdd from '../pages/chongdianzhuangbaoxiu/add'
import chongdianchangshiList from '../pages/chongdianchangshi/list'
import chongdianchangshiDetail from '../pages/chongdianchangshi/detail'
import chongdianchangshiAdd from '../pages/chongdianchangshi/add'
import xinnengyuangonggaoList from '../pages/xinnengyuangonggao/list'
import xinnengyuangonggaoDetail from '../pages/xinnengyuangonggao/detail'
import xinnengyuangonggaoAdd from '../pages/xinnengyuangonggao/add'
import discusschongdianchangshiList from '../pages/discusschongdianchangshi/list'
import discusschongdianchangshiDetail from '../pages/discusschongdianchangshi/detail'
import discusschongdianchangshiAdd from '../pages/discusschongdianchangshi/add'

const originalPush = VueRouter.prototype.push
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}

//配置路由
export default new VueRouter({
	routes:[
		{
      path: '/',
      redirect: '/index/home'
    },
		{
			path: '/index',
			component: Index,
			children:[
				{
					path: 'home',
					component: Home
				},
				{
					path: 'center',
					component: Center,
				},
				{
					path: 'pay',
					component: payList,
				},
				{
					path: 'storeup',
					component: Storeup
				},
				{
					path: 'yonghu',
					component: yonghuList
				},
				{
					path: 'yonghuDetail',
					component: yonghuDetail
				},
				{
					path: 'yonghuAdd',
					component: yonghuAdd
				},
				{
					path: 'chongdianzhuangleibie',
					component: chongdianzhuangleibieList
				},
				{
					path: 'chongdianzhuangleibieDetail',
					component: chongdianzhuangleibieDetail
				},
				{
					path: 'chongdianzhuangleibieAdd',
					component: chongdianzhuangleibieAdd
				},
				{
					path: 'chongdianzhuang',
					component: chongdianzhuangList
				},
				{
					path: 'chongdianzhuangDetail',
					component: chongdianzhuangDetail
				},
				{
					path: 'chongdianzhuangAdd',
					component: chongdianzhuangAdd
				},
				{
					path: 'yuyuechongdian',
					component: yuyuechongdianList
				},
				{
					path: 'yuyuechongdianDetail',
					component: yuyuechongdianDetail
				},
				{
					path: 'yuyuechongdianAdd',
					component: yuyuechongdianAdd
				},
				{
					path: 'chongdianzhuangdingdan',
					component: chongdianzhuangdingdanList
				},
				{
					path: 'chongdianzhuangdingdanDetail',
					component: chongdianzhuangdingdanDetail
				},
				{
					path: 'chongdianzhuangdingdanAdd',
					component: chongdianzhuangdingdanAdd
				},
				{
					path: 'chongdianzhuangbaoxiu',
					component: chongdianzhuangbaoxiuList
				},
				{
					path: 'chongdianzhuangbaoxiuDetail',
					component: chongdianzhuangbaoxiuDetail
				},
				{
					path: 'chongdianzhuangbaoxiuAdd',
					component: chongdianzhuangbaoxiuAdd
				},
				{
					path: 'chongdianchangshi',
					component: chongdianchangshiList
				},
				{
					path: 'chongdianchangshiDetail',
					component: chongdianchangshiDetail
				},
				{
					path: 'chongdianchangshiAdd',
					component: chongdianchangshiAdd
				},
				{
					path: 'xinnengyuangonggao',
					component: xinnengyuangonggaoList
				},
				{
					path: 'xinnengyuangonggaoDetail',
					component: xinnengyuangonggaoDetail
				},
				{
					path: 'xinnengyuangonggaoAdd',
					component: xinnengyuangonggaoAdd
				},
				{
					path: 'discusschongdianchangshi',
					component: discusschongdianchangshiList
				},
				{
					path: 'discusschongdianchangshiDetail',
					component: discusschongdianchangshiDetail
				},
				{
					path: 'discusschongdianchangshiAdd',
					component: discusschongdianchangshiAdd
				},
			]
		},
		{
			path: '/login',
			component: Login
		},
		{
			path: '/register',
			component: Register
		},
	]
})
