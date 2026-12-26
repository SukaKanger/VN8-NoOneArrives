# VN8 角色预加载调度（staging 生成；合并后挂到底座预加载钩子）
# 状态：待合并后实装。本模块当前仅声明预加载 tag 清单，不含任何 predict / start_predict / prepare_image 调用；
#       实际入队由底座在首帧渲染完成后异步触发，splash / 加载动画期间不得 predict（时序硬约束见 README 第 3 节）。
init offset = 3

define FV_PRELOAD_TAGS = [
    "qizhiyuan",
    "shangguanzhixing",
    "wenjingchuan",
    "chenglicheng",
    "shaozhengping",
    "yuepeng",
    "wenshaoting",
    "yelang",
]
define FV_PRELOAD_TAGS_VN8 = FV_PRELOAD_TAGS
