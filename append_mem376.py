# -*- coding: utf-8 -*-
daily = "C:/Users/Administrator/WorkBuddy/2026-10-31-11-40-37/tvbox-probe/.workbuddy/memory/2026-12-29.md"
auto = "C:/Users/Administrator/WorkBuddy/2026-10-31-11-40-37/tvbox-probe/.workbuddy/memory/automations/1c737d40-27ef-4430-96b0-53940285aff2/memory.md"
d = """

## 15:00 第 376 轮 延迟重排推送
- rank.py 45 种子 33 有延迟 / 1 全不通(maoyanapi) / 11 仅列表通；build.py 102 站、严格直连 19 通过；0 淘汰 / 1 降级带 ~（爱奇艺 2345ms~，fail=2）；红牛 www→hnm3u8 换线。
- mirror.py 重试 1 次成功：head 7c6dd5e9 → attempt1 trees 502、attempt2 commit cd81f651（tree 60d6622e）；线上 curl 200 / 102 站 / md5 1cc87bcf 与本地一致。
"""
a = """
## 第 376 轮 2026-12-29 15:00 — 判据通过（严格直连 19 ≥ 15），重试 1 次后推送成功
- 备份 bak20261229_1500_{my,rank,build_state,build,desktop}.json；日志 rank376.log / build376.log / verify376.py / verify376b.py / retry376.sh / mirror376_1..2.log。build.py md5 33ed5bd1 前后一致；parses/flags/lives/spider 与备份 EQUAL；102 站无增删。
- rank.py：45 种子 33 有延迟（假搜索：jacloudapi 88 66498=66498 白名单外、wujinapi.com 141 128544=128544、wujinapi.me 144 128544、zuidapi 151 127722≈127724）/ 1 全不通（maoyanapi）/ 11 仅列表通（搜索均 0）。裸最快：jacloudapi 88（白名单外）、jyzyapi jinyingm3u8 93、hongniuzy2 www/huyaapi at/json 131。
- build.py：102 站（直连 20 + 无损云 + 弹幕仓 + 蜘蛛 80；type0:22 / type3:80）；严格直连 19 ≥ 15 通过；state 34 条，仅 iqiyizyapi fail=2；0 淘汰 / 1 带 ~（📺爱奇艺 2345ms~ 压末尾）。my.json md5 1cc87bcf；desktop.json md5 73ca2eb0。
- 同品牌换线 1 处：红牛 www.hongniuzy2.com→hongniuzy2.com/from/hnm3u8（s_21e9cfadc2→s_c7c02a0452）；量子回标准线路。
- 顺序（中位数）：金鹰93、火狐129、红牛136、量子137、光速149、最大151[不参搜]、暴风154、无尽159[不参搜]、极速159、虎牙163、速播297、巨量332、玉兔356、百度云373、非凡380、电影天堂384、360 630、新浪691、魔都716、无损云2150、弹幕仓4067、爱奇艺2345~[降级]；其后 80 蜘蛛站无 ms。最快 3：金鹰93、火狐129、红牛136；最慢 3（实测）：弹幕仓4067、爱奇艺2345、无损云2150。
- 推送：head 7c6dd5e9（上轮所推，未被覆盖）。attempt1 34 分钟上传 1528 文件后 git/trees 502；重取 head 仍 7c6dd5e9；attempt2 35 分钟成功 push commit cd81f651 tree 60d6622e。
- 验证：curl 200 / 20157B / md5 1cc87bcf 与本地一致 / 102 站 / 前 5 站名均带 ms（金鹰93、火狐129、红牛136、量子137、光速149）；远端 head = cd81f651。curl --noproxy 本轮首次连接失败，改用默认代理成功。
"""
with open(daily, "a", encoding="utf-8") as f:
    f.write(d)
with open(auto, "a", encoding="utf-8") as f:
    f.write(a)
print("appended")
