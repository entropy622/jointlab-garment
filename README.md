# JointLab Garment · 角色制衣

一套给人和 AI 助手一起用的中文制衣 Skill。以黑天鹅四层裙为例，从三视图、版型、褶皱走到材质和动态试衣。可以只用 Blender，Marvelous Designer 可选。

![裙摆校样示意，左为偏差较大的初版，右为调整后，虚线是目标轮廓](examples/compare.svg)

**先玩一下**　[下载 ZIP](https://github.com/entropy622/jointlab-garment/archive/refs/heads/main.zip)，解压后双击 `examples/demo.html`，拖动滑杆比较前后两版的腰线和裙摆。示意图为自绘矢量图。

**安装到 Codex**　把含有 `SKILL.md` 的目录改名为 `jointlab-garment`，放进 `~/.agents/skills/`。也可以直接执行下面的命令。已有同名技能时请另选空目录试用。重启 Codex 后输入示例请求。

```sh
git clone https://github.com/entropy622/jointlab-garment.git ~/.agents/skills/jointlab-garment
```

> 用 $jointlab-garment 对比我上传的设定图和试衣截图。保持人体比例，先找出裙摆轮廓偏差最大的两处，再说明哪些改纸样，哪些改材质。只使用 Blender。

**直接阅读**　[工序索引](SKILL.md) · [四层裙制版](references/marvelous-designer.md) · [用自己的图做校样](references/overlay.md) · [穿模排查](references/motion.md)

生成新叠图页只需 Python 3.9+ 标准库。操作建模软件需要自己安装软件并接好相应工具。仓库提供方法和叠图工具，不含模型、动作、贴图、商业软件或自动建模插件。

[MIT](LICENSE) 适用于本仓库内容。外链素材按各自授权使用。
