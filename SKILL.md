---
name: jointlab-garment
description: 角色服装建模与试衣。用于参考图转三视图、叠图校样、Blender 裁片和褶皱、Marvelous Designer 制版、织物 PBR、绑定与动作穿模排查。适合 MMD 和游戏角色换装。
---

# JointLab 角色制衣

先看用户提供的参考、可编辑角色、单位、目标姿势和输出平台。沿用可用的工具和已确认版本，只读当前问题对应的章节。缺少工程时先交付可执行的拆版与检查方案，明确哪些步骤还没有在软件中做过。

- **看起来不像原设**　[三视图](references/turnaround.md) · [叠图校样](references/overlay.md) · [裁片与间隙](references/fitting.md)
- **像硬壳、褶子重复**　[褶皱走向](references/folds.md) · [MD 四层裙案例](references/marvelous-designer.md) · [Blender 布料与缝合](references/cloth.md) · [针织和围裹裙](references/rehearsal.md)
- **灰模对，渲染不对**　[找面料和许可](references/free-textures.md) · [导图与对照](references/material-iteration.md) · [EEVEE 与贴图通道](references/eevee-pbr.md)
- **静态好看，动作穿模**　[权重、碰撞与缓存](references/motion.md)

先保住角色比例，固定机位比较每次改动。输出一组能说明结果的前后图或测量值，简述改动、原因、实测范围和仍需确认之处。不要把单帧定形描述成连续布料解算。
