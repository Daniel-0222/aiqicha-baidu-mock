### 描述

企业详情页头部的 header 导航栏中搜索框使用了与 CSS 不匹配的 class 名称，导致搜索框在非首页页面上没有正确的样式显示。

### 复现步骤

1. 进入搜索结果页或企业详情页
2. 观察页面顶部的 header 导航栏
3. 查看搜索框的外观样式

### 期望行为

Header 中的搜索框应为圆角输入框，右侧有蓝色"查一下"按钮，整体紧凑美观，与原站 header 搜索栏一致。

### 实际行为

Header 搜索框缺乏样式，显示为浏览器默认的无边框输入框和无样式按钮，没有圆角、背景色等视觉效果。

### 补充信息

- base.html 中 header 搜索框使用 class `.search-bar`、`.search-input`、`.search-btn`
- 但 CSS 中定义的 header 搜索样式对应的 class 是 `.header-search`、`.header-search-input`、`.header-search-btn`
- Logo 部分也类似：模板用 `.logo`，CSS 定义的是 `.header-logo-text`
