const base = {
    get() {
        return {
            url : "http://localhost:8080/python9k351/",
            name: "python9k351",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/python9k351/front/dist/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "充电桩共享服务管理系统"
        } 
    }
}
export default base
