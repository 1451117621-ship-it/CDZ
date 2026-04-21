import Vue from 'vue';
//配置路由
import VueRouter from 'vue-router'
Vue.use(VueRouter);
//1.创建组件
import Index from '@/views/index'
import Home from '@/views/home'
import Login from '@/views/login'
import NotFound from '@/views/404'
import UpdatePassword from '@/views/update-password'
import pay from '@/views/pay'
import register from '@/views/register'
import center from '@/views/center'
	import xinnengyuangonggao from '@/views/modules/xinnengyuangonggao/list'
	import chongdianzhuang from '@/views/modules/chongdianzhuang/list'
	import chongdianzhuangdingdan from '@/views/modules/chongdianzhuangdingdan/list'
	import yonghu from '@/views/modules/yonghu/list'
	import chat from '@/views/modules/chat/list'
	import yuyuechongdian from '@/views/modules/yuyuechongdian/list'
	import chongdianzhuangleibie from '@/views/modules/chongdianzhuangleibie/list'
	import chongdianzhuangbaoxiu from '@/views/modules/chongdianzhuangbaoxiu/list'
	import discusschongdianchangshi from '@/views/modules/discusschongdianchangshi/list'
	import chongdianchangshi from '@/views/modules/chongdianchangshi/list'
	import config from '@/views/modules/config/list'


//2.配置路由   注意：名字
export const routes = [{
	path: '/',
	name: '系统首页',
	component: Index,
	children: [{
		// 这里不设置值，是把main作为默认页面
		path: '/',
		name: '系统首页',
		component: Home,
		meta: {icon:'', title:'center', affix: true}
	}, {
		path: '/updatePassword',
		name: '修改密码',
		component: UpdatePassword,
		meta: {icon:'', title:'updatePassword'}
	}, {
		path: '/pay',
		name: '支付',
		component: pay,
		meta: {icon:'', title:'pay'}
	}, {
		path: '/center',
		name: '个人信息',
		component: center,
		meta: {icon:'', title:'center'}
	}
	,{
		path: '/xinnengyuangonggao',
		name: '新能源公告',
		component: xinnengyuangonggao
	}
	,{
		path: '/chongdianzhuang',
		name: '充电桩',
		component: chongdianzhuang
	}
	,{
		path: '/chongdianzhuangdingdan',
		name: '充电桩订单',
		component: chongdianzhuangdingdan
	}
	,{
		path: '/yonghu',
		name: '用户',
		component: yonghu
	}
	,{
		path: '/chat',
		name: '智能客服',
		component: chat
	}
	,{
		path: '/yuyuechongdian',
		name: '预约充电',
		component: yuyuechongdian
	}
	,{
		path: '/chongdianzhuangleibie',
		name: '充电桩类别',
		component: chongdianzhuangleibie
	}
	,{
		path: '/chongdianzhuangbaoxiu',
		name: '充电桩报修',
		component: chongdianzhuangbaoxiu
	}
	,{
		path: '/discusschongdianchangshi',
		name: '充电常识评论',
		component: discusschongdianchangshi
	}
	,{
		path: '/chongdianchangshi',
		name: '充电常识',
		component: chongdianchangshi
	}
	,{
		path: '/config',
		name: '轮播图管理',
		component: config
	}
	]
	},
	{
		path: '/login',
		name: 'login',
		component: Login,
		meta: {icon:'', title:'login'}
	},
	{
		path: '/register',
		name: 'register',
		component: register,
		meta: {icon:'', title:'register'}
	},
	{
		path: '*',
		component: NotFound
	}
]
//3.实例化VueRouter  注意：名字
const router = new VueRouter({
	mode: 'hash',
	/*hash模式改为history*/
	routes // （缩写）相当于 routes: routes
})
const originalPush = VueRouter.prototype.push
//修改原型对象中的push方法
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}
export default router;
