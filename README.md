# 英语训练营

[打开独立训练营](https://zhaokui1985.github.io/EnglishAcademy/) · [打开家庭版](https://zhaokui1985.github.io/EnglishAdventure/mobile/)

V40：在当前学期按到期日、薄弱点和新题智能组题。错题答完可追加同类练习（有候选题且未满 20 题时，指定任务除外）。错题本支持打印当前学期最多 20 题，参考答案单独分页。复习间隔为 1、3、7、14、30 天；当天重做不会提前升级。更新 `academy/review.js` 后执行 `python academy/update40.py` 同步两个入口。

独立训练营使用本地档案和经典奖励码。要在训练和冒险中共用余额、220 件商品和学生快照，请从家庭版登录同一学生账户。

浏览器离线训练客户端与同步题库，家庭版（[EnglishAdventure](https://github.com/zhaokui1985/EnglishAdventure)）的构建输入。包含按学期组织的 876 道同步题、学习积分商城、奖励码与学习档案备份。

- `index.html` / `开始训练.html`：训练营客户端
- `冒险联动版.html`：冒险游戏联动客户端（家庭版构建输入）
- `职业与换装图鉴.html`：职业与装备图鉴
- 练习题和答案已内置。原卷仅供本地整理题库，不随项目发布。
- `academy/`：题库、商城、奖励、档案与导入脚本

在相邻目录克隆 [EnglishAdventure](https://github.com/zhaokui1985/EnglishAdventure) 后，运行 `py -X utf8 v35/build.py` 即可生成家庭版。学习题库版权归原作者所有，请仅用于家庭学习。
