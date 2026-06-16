import {
  C,
  FONT,
  addBase,
  addBulletList,
  addCard,
  addMetric,
  addNumberList,
  addPanel,
  addScreenshot,
  addSectionLabel,
  addTable,
} from "./common.mjs";

const IMG = "/Users/rain/Documents/荣河工厂项目/最后一稿";

export async function renderSlide(number, presentation, ctx) {
  switch (number) {
    case 1:
      return cover(presentation, ctx);
    case 2:
      return overview(presentation, ctx);
    case 3:
      return goals(presentation, ctx);
    case 4:
      return reactors(presentation, ctx);
    case 5:
      return materials(presentation, ctx);
    case 6:
      return architecture(presentation, ctx);
    case 7:
      return groupOne(presentation, ctx);
    case 8:
      return groupTwo(presentation, ctx);
    case 9:
      return trend(presentation, ctx);
    case 10:
      return records(presentation, ctx);
    case 11:
      return recipe(presentation, ctx);
    case 12:
      return topologyWarning(presentation, ctx);
    case 13:
      return clientSettings(presentation, ctx);
    case 14:
      return assistedSettings(presentation, ctx);
    case 15:
      return materialLogic(presentation, ctx);
    case 16:
      return animationLogic(presentation, ctx);
    case 17:
      return dataStorage(presentation, ctx);
    case 18:
      return implementation(presentation, ctx);
    case 19:
      return delivery(presentation, ctx);
    default:
      throw new Error(`Unknown slide ${number}`);
  }
}

async function cover(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.addShape(slide, { left: 0, top: 0, width: ctx.W, height: ctx.H, fill: C.navy });
  await ctx.addImage(slide, {
    path: `${IMG}/最终主页.png`,
    left: 500,
    top: 0,
    width: 780,
    height: 720,
    fit: "cover",
  });
  ctx.addShape(slide, { left: 0, top: 0, width: 610, height: 720, fill: C.navy });
  ctx.addShape(slide, { left: 0, top: 0, width: 14, height: 720, fill: C.cyan });
  ctx.addText(slide, {
    text: "反应釜监控系统",
    left: 64,
    top: 158,
    width: 420,
    height: 62,
    fontSize: 48,
    bold: true,
    color: C.white,
    typeface: FONT,
  });
  ctx.addText(slide, {
    text: "软件建设方案",
    left: 64,
    top: 230,
    width: 420,
    height: 68,
    fontSize: 38,
    bold: true,
    color: "#9ED4FF",
    typeface: FONT,
  });
  ctx.addShape(slide, { left: 64, top: 326, width: 90, height: 5, fill: C.cyan });
  ctx.addText(slide, {
    text: "软件建设与实施沟通方案",
    left: 64,
    top: 354,
    width: 430,
    height: 40,
    fontSize: 22,
    color: "#DDEBFF",
    typeface: FONT,
  });
  ctx.addText(slide, {
    text: "版本：V1.0\n日期：2026年6月14日",
    left: 64,
    top: 520,
    width: 350,
    height: 72,
    fontSize: 18,
    color: "#DDEBFF",
    typeface: FONT,
  });
  return slide;
}

async function overview(presentation, ctx) {
  const slide = addBase(presentation, ctx, "一、项目概述", "项目定位");
  addSectionLabel(slide, ctx, "建设背景与系统定位");
  addCard(slide, ctx, {
    title: "建设背景",
    body: "提高反应釜生产过程的可视化程度，便于现场人员及时掌握设备运行情况，并形成可查询的生产过程数据。",
    left: 55,
    top: 145,
    width: 560,
    height: 170,
  });
  addCard(slide, ctx, {
    title: "部署方式",
    body: "系统部署在生产现场电脑上，采集现有反应釜的重量、温度数据，并以工艺流程图展示设备与物料变化。",
    left: 55,
    top: 335,
    width: 560,
    height: 170,
    accent: C.cyan,
  });
  addCard(slide, ctx, {
    title: "功能范围",
    body: "提供实时监控、历史趋势、历史记录和配方维护等功能。",
    left: 645,
    top: 145,
    width: 560,
    height: 170,
    accent: C.green,
  });
  addCard(slide, ctx, {
    title: "控制边界",
    body: "系统以数据采集、状态展示、过程记录和历史查询为主要目标，不直接控制现场阀门、电机、泵等生产设备。",
    left: 645,
    top: 335,
    width: 560,
    height: 170,
    accent: C.amber,
  });
  ctx.addText(slide, {
    text: "单机部署  ·  不依赖互联网  ·  现场电脑独立运行",
    left: 55,
    top: 555,
    width: 1150,
    height: 60,
    fontSize: 26,
    bold: true,
    color: C.navy,
    typeface: FONT,
    align: "center",
    valign: "middle",
    fill: C.pale,
  });
  return slide;
}

async function goals(presentation, ctx) {
  const slide = addBase(presentation, ctx, "二、建设目标", "8项建设目标");
  addNumberList(slide, ctx, [
    "集中显示现场反应釜重量和温度数据",
    "通过动态图形展示不同反应釜的生产状态",
    "根据重量变化和配方顺序辅助判断当前物料与工艺阶段",
    "自动记录重量、温度和搅拌状态",
  ], { left: 58, top: 135, width: 555, lineHeight: 112, fontSize: 20 });
  addNumberList(slide, ctx, [
    "按反应釜和时间范围查询历史数据",
    "支持甲方维护产品配方和加料步骤",
    "显示通讯、数据存储等系统运行状态",
    "为批次管理、报表等后续功能预留扩展条件",
  ], { left: 665, top: 135, width: 555, lineHeight: 112, fontSize: 20, accent: C.cyan });
  return slide;
}

async function reactors(presentation, ctx) {
  const slide = addBase(presentation, ctx, "三、建设范围", "监控设备范围");
  addMetric(slide, ctx, { value: "8", label: "监控反应釜", left: 55, top: 112 });
  addMetric(slide, ctx, { value: "2", label: "实时监控画面", left: 255, top: 112, color: C.cyan });
  addMetric(slide, ctx, { value: "5 + 3", label: "两组设备结构", left: 455, top: 112, width: 220, color: C.green });
  addCard(slide, ctx, {
    title: "第一组：1-5号反应釜",
    body: "RC-25-1\nRC-25-2\nRC-25-3\nRC-25-4\nRC-25-5",
    left: 55,
    top: 255,
    width: 540,
    height: 330,
    size: 25,
  });
  addCard(slide, ctx, {
    title: "第二组：1-3号反应釜",
    body: "RC-5\nRC-5-1\nRC-5-2",
    left: 625,
    top: 255,
    width: 540,
    height: 245,
    accent: C.cyan,
    size: 25,
  });
  ctx.addText(slide, {
    text: "第二组页面名称暂按设计稿使用“1-3号反应釜”，最终名称可由双方在交付前统一确认。",
    left: 625,
    top: 520,
    width: 540,
    height: 65,
    fontSize: 17,
    color: C.muted,
    typeface: FONT,
  });
  return slide;
}

async function materials(presentation, ctx) {
  const slide = addBase(presentation, ctx, "三、建设范围", "固定物料范围");
  addSectionLabel(slide, ctx, "系统目前按设计稿配置12种固定物料");
  addTable(slide, ctx,
    ["序号", "界面显示名称", "序号", "界面显示名称"],
    [
      ["1", "SO₄", "7", "SMS-3"],
      ["2", "H₂O", "8", "柠檬YG"],
      ["3", "2号液体①", "9", "SMS1-200"],
      ["4", "2号液体②", "10", "SMS2-200"],
      ["5", "2号物剂", "11", "Al(OH)₃"],
      ["6", "SMS-9", "12", "H₂SO₄"],
    ],
    { left: 115, top: 165, widths: [100, 420, 100, 420], rowHeight: 55, fontSize: 20 },
  );
  ctx.addText(slide, {
    text: "上述物料名称以甲方最终确认结果为准。软件支持后续调整显示名称。",
    left: 115,
    top: 585,
    width: 1040,
    height: 48,
    fontSize: 18,
    color: C.muted,
    typeface: FONT,
    align: "center",
  });
  return slide;
}

async function architecture(presentation, ctx) {
  const slide = addBase(presentation, ctx, "四、系统总体结构", "单机部署");
  const cards = [
    ["1", "数据采集", "读取称重仪表、温度仪表及通讯状态"],
    ["2", "实时监控", "显示原料罐、反应釜、管线、阀门、搅拌及实时数据"],
    ["3", "数据判断", "依据重量变化、配方顺序和标定参数辅助判断；搅拌使用真实反馈"],
    ["4", "历史存储", "在本机数据库保存重量、温度和状态记录"],
    ["5", "查询与配置", "提供趋势查询、记录查询和配方配置功能"],
  ];
  cards.forEach((card, i) => {
    const left = 45 + i * 246;
    addPanel(slide, ctx, { left, top: 190, width: 215, height: 300, fill: i === 2 ? C.pale : C.white });
    ctx.addShape(slide, { geometry: "ellipse", left: left + 72, top: 132, width: 70, height: 70, fill: i === 2 ? C.green : C.blue });
    ctx.addText(slide, {
      text: card[0], left: left + 72, top: 132, width: 70, height: 70,
      fontSize: 29, bold: true, color: C.white, typeface: FONT, align: "center", valign: "middle",
    });
    ctx.addText(slide, {
      text: card[1], left: left + 15, top: 225, width: 185, height: 40,
      fontSize: 22, bold: true, color: C.navy, typeface: FONT, align: "center",
    });
    ctx.addText(slide, {
      text: card[2], left: left + 20, top: 285, width: 175, height: 155,
      fontSize: 17, color: C.ink, typeface: FONT, align: "center",
    });
  });
  ctx.addText(slide, {
    text: "系统采用单机部署方式，不依赖互联网，可在现场电脑上独立运行。",
    left: 125,
    top: 548,
    width: 1030,
    height: 62,
    fontSize: 25,
    bold: true,
    color: C.navy,
    typeface: FONT,
    align: "center",
    valign: "middle",
    fill: C.pale,
  });
  return slide;
}

async function groupOne(presentation, ctx) {
  const slide = addBase(presentation, ctx, "五、软件页面及功能", "统一导航与1-5号实时监控");
  addScreenshot(slide, ctx, `${IMG}/最终主页.png`, { left: 470, top: 108, width: 750, height: 530 });
  addSectionLabel(slide, ctx, "统一顶部导航", 45, 106, C.blue, 350);
  addBulletList(slide, ctx, [
    "系统名称、公司名称",
    "两个反应釜分组切换",
    "趋势、记录、配方入口",
    "系统时间与通讯状态",
  ], { left: 55, top: 150, width: 380, fontSize: 18, lineHeight: 42 });
  addSectionLabel(slide, ctx, "1-5号实时监控", 45, 345, C.green, 350);
  addBulletList(slide, ctx, [
    "10个原料罐及工艺管线",
    "实时重量、温度与加料计时",
    "搅拌、管线、阀门动态图形",
    "底部公共管线及泵状态动画",
  ], { left: 55, top: 390, width: 380, fontSize: 18, lineHeight: 43, bulletColor: C.green });
  return slide;
}

async function groupTwo(presentation, ctx) {
  const slide = addBase(presentation, ctx, "五、软件页面及功能", "1-3号实时监控");
  addScreenshot(slide, ctx, `${IMG}/监控2页面.png`, { left: 455, top: 105, width: 770, height: 535 });
  addSectionLabel(slide, ctx, "监控对象", 45, 108, C.blue, 340);
  addBulletList(slide, ctx, [
    "原料罐：Al(OH)₃、H₂O、H₂SO₄",
    "反应釜：RC-5、RC-5-1、RC-5-2",
    "RC-5向RC-5-1或RC-5-2转料",
    "RC-5-1、RC-5-2进入下一程序",
  ], { left: 55, top: 154, width: 365, fontSize: 18, lineHeight: 47 });
  addPanel(slide, ctx, { left: 45, top: 398, width: 370, height: 155, fill: C.pale });
  ctx.addText(slide, {
    text: "明确显示范围",
    left: 68, top: 420, width: 320, height: 34,
    fontSize: 20, bold: true, color: C.navy, typeface: FONT,
  });
  ctx.addText(slide, {
    text: "第二组实时监控页面不显示温度，只显示三台反应釜的实时重量及相关工艺状态。",
    left: 68, top: 465, width: 320, height: 68,
    fontSize: 18, color: C.ink, typeface: FONT,
  });
  return slide;
}

async function trend(presentation, ctx) {
  const slide = addBase(presentation, ctx, "五、软件页面及功能", "趋势页面");
  addScreenshot(slide, ctx, `${IMG}/趋势.png`, { left: 435, top: 105, width: 790, height: 540 });
  addSectionLabel(slide, ctx, "查询条件", 42, 110, C.blue, 330);
  addBulletList(slide, ctx, [
    "选择反应釜",
    "最近1 / 4 / 12 / 24小时",
    "自定义时间范围",
  ], { left: 55, top: 155, width: 330, fontSize: 19, lineHeight: 48 });
  addSectionLabel(slide, ctx, "显示内容", 42, 350, C.green, 330);
  addBulletList(slide, ctx, [
    "重量变化趋势",
    "温度变化趋势",
    "搅拌运行与停止状态",
  ], { left: 55, top: 395, width: 330, fontSize: 19, lineHeight: 48, bulletColor: C.green });
  return slide;
}

async function records(presentation, ctx) {
  const slide = addBase(presentation, ctx, "五、软件页面及功能", "记录页面");
  addScreenshot(slide, ctx, `${IMG}/记录.png`, { left: 430, top: 106, width: 795, height: 535 });
  addSectionLabel(slide, ctx, "记录类型", 42, 110, C.blue, 325);
  addBulletList(slide, ctx, [
    "重量记录",
    "温度记录",
    "搅拌记录",
  ], { left: 55, top: 155, width: 325, fontSize: 20, lineHeight: 48 });
  addSectionLabel(slide, ctx, "查询与展示", 42, 335, C.cyan, 325);
  addBulletList(slide, ctx, [
    "按反应釜和时间范围查询",
    "记录时间、数据值、数据状态",
    "最大值、最小值、平均值",
    "分页查看",
  ], { left: 55, top: 380, width: 335, fontSize: 18, lineHeight: 44, bulletColor: C.cyan });
  ctx.addText(slide, {
    text: "设计稿含“导出记录”。若本期确认启用，可提供CSV；Excel或PDF另行确认。",
    left: 45, top: 570, width: 350, height: 70,
    fontSize: 15, color: C.muted, typeface: FONT,
  });
  return slide;
}

async function recipe(presentation, ctx) {
  const slide = addBase(presentation, ctx, "五、软件页面及功能", "配方配置页面");
  addScreenshot(slide, ctx, `${IMG}/配方.png`, { left: 460, top: 104, width: 765, height: 540 });
  addSectionLabel(slide, ctx, "甲方可维护内容", 42, 108, C.blue, 355);
  addBulletList(slide, ctx, [
    "目标温度上下限",
    "加料步骤顺序",
    "每一步使用的物料",
    "每一步目标加料重量",
    "每一步参考加料时间",
    "步骤新增、修改、删除与保存",
  ], { left: 55, top: 153, width: 365, fontSize: 18, lineHeight: 46 });
  addPanel(slide, ctx, { left: 44, top: 475, width: 380, height: 140, fill: C.pale });
  ctx.addText(slide, {
    text: "固定内容",
    left: 66, top: 495, width: 330, height: 28,
    fontSize: 19, bold: true, color: C.navy, typeface: FONT,
  });
  ctx.addText(slide, {
    text: "配方名称、适用反应釜、原料罐与物料对应关系、画面管线关系在实施时固定。",
    left: 66, top: 535, width: 330, height: 63,
    fontSize: 17, color: C.ink, typeface: FONT,
  });
  return slide;
}

async function topologyWarning(presentation, ctx) {
  const slide = addBase(presentation, ctx, "配方配置边界", "需要甲方重点确认");
  ctx.addShape(slide, { left: 48, top: 112, width: 1184, height: 510, fill: C.redPale, line: ctx.line(C.red, 3) });
  ctx.addShape(slide, { geometry: "ellipse", left: 92, top: 158, width: 72, height: 72, fill: C.red });
  ctx.addText(slide, {
    text: "!",
    left: 92, top: 154, width: 72, height: 78,
    fontSize: 48, bold: true, color: C.white, typeface: FONT, align: "center", valign: "middle",
  });
  ctx.addText(slide, {
    text: "步骤物料只能在该反应釜当前已经连接的原料罐范围内选择。",
    left: 195,
    top: 150,
    width: 965,
    height: 92,
    fontSize: 30,
    bold: true,
    color: C.red,
    typeface: FONT,
    valign: "middle",
  });
  ctx.addShape(slide, { left: 92, top: 270, width: 1068, height: 2, fill: "#E8A4A4" });
  ctx.addText(slide, {
    text: "如果需要增加新的物料来源、选择当前管线未连接的物料、改变适用反应釜，或者改变原料罐与物料的对应关系，则需要同步修改监控页面的管线和动画逻辑，由程序开发人员根据新需求调整。",
    left: 92,
    top: 310,
    width: 1068,
    height: 200,
    fontSize: 27,
    bold: true,
    color: C.ink,
    typeface: FONT,
    valign: "middle",
  });
  ctx.addText(slide, {
    text: "页面管线、动画逻辑与现场固定连接关系必须保持一致",
    left: 92,
    top: 548,
    width: 1068,
    height: 46,
    fontSize: 20,
    bold: true,
    color: C.red,
    typeface: FONT,
    align: "center",
  });
  return slide;
}

async function clientSettings(presentation, ctx) {
  const slide = addBase(presentation, ctx, "六、甲方可自行设置的内容", "日常生产配置");
  addTable(slide, ctx,
    ["配置内容", "甲方可执行操作", "使用说明"],
    [
      ["目标温度范围", "修改上下限", "显示配方工艺要求，不直接控制加热设备"],
      ["加料步骤", "新增、删除、调整", "必须在既定管线框架内维护"],
      ["步骤物料", "选择", "只能选择已连接原料罐对应物料"],
      ["目标加料重量", "修改", "单位为kg"],
      ["参考加料时间", "修改", "用于界面显示和生产参考"],
      ["历史查询时间", "自由选择", "快捷时间和自定义时间"],
      ["查询反应釜", "自由选择", "趋势和记录页面均可选择"],
    ],
    { left: 58, top: 130, widths: [250, 285, 625], rowHeight: 57, fontSize: 17 },
  );
  return slide;
}

async function assistedSettings(presentation, ctx) {
  const slide = addBase(presentation, ctx, "六、配置权限边界", "实施人员协助与技术设置");
  addCard(slide, ctx, {
    title: "首次实施统一配置，后续由程序人员调整",
    body: "配方名称、适用反应釜、固定物料显示名称、原料罐与物料对应关系、工艺基准重量、加料开始判断阈值、加料停止稳定时间、RC-5转料判断参数、页面分组名称、历史数据保留时间。",
    left: 55, top: 125, width: 570, height: 255, accent: C.amber, size: 18,
  });
  addCard(slide, ctx, {
    title: "仅限技术人员设置",
    body: "串口或网络通讯方式、仪表通讯地址、波特率/校验位/停止位、Modbus寄存器、数据类型和字节顺序、重量温度缩放系数、数据有效范围、数据库路径与备份参数、软件启动与系统自启动。",
    left: 655, top: 125, width: 570, height: 255, accent: C.navy, size: 18,
  });
  addPanel(slide, ctx, { left: 55, top: 420, width: 1170, height: 150, fill: C.pale });
  ctx.addText(slide, {
    text: "配置完成后，页面结构和业务关系原则上固定，不在软件中开放重新配置。",
    left: 85, top: 445, width: 1110, height: 38,
    fontSize: 24, bold: true, color: C.navy, typeface: FONT, align: "center",
  });
  ctx.addText(slide, {
    text: "确需调整时，应由甲方提出需求，由程序开发人员同步修改页面管线、动画关系和程序逻辑；现场调试完成后的参数应先记录原值再调整。",
    left: 95, top: 505, width: 1090, height: 50,
    fontSize: 18, color: C.ink, typeface: FONT, align: "center",
  });
  return slide;
}

async function materialLogic(presentation, ctx) {
  const slide = addBase(presentation, ctx, "七、软件判断逻辑", "加料状态与当前物料");
  addCard(slide, ctx, {
    title: "7.1 加料状态判断",
    body: "重量持续增加：正在加料\n重量保持稳定：停止或稳定\n重量持续下降：出料或转料\n通讯中断：停止判断并显示离线\n\n软件对重量数据进行平滑处理，减少动画频繁切换。",
    left: 55, top: 120, width: 455, height: 460, size: 20,
  });
  ctx.addShape(slide, { left: 535, top: 120, width: 690, height: 460, fill: C.redPale, line: ctx.line(C.red, 2) });
  ctx.addText(slide, {
    text: "7.2 当前物料判断 · 重点说明",
    left: 565, top: 145, width: 630, height: 40,
    fontSize: 23, bold: true, color: C.red, typeface: FONT,
  });
  ctx.addText(slide, {
    text: "当前物料不是由原料罐或阀门传感器直接识别，而是软件根据固定配方顺序、反应釜重量变化和累计重量区间进行判断。",
    left: 565, top: 205, width: 630, height: 88,
    fontSize: 21, bold: true, color: C.ink, typeface: FONT,
  });
  addBulletList(slide, ctx, [
    "必须按配方顺序加料",
    "不得跳过工艺步骤",
    "不得同时加入两种物料",
    "判断依据包含目标重量、基准重量、累计重量和现场标定范围",
  ], { left: 570, top: 315, width: 610, fontSize: 18, lineHeight: 45, bulletColor: C.red });
  ctx.addText(slide, {
    text: "发生跳步、同时加料、临时改变顺序或重量差异较大时，软件显示结果可能与现场实际不一致。",
    left: 565, top: 500, width: 630, height: 54,
    fontSize: 18, bold: true, color: C.red, typeface: FONT,
  });
  return slide;
}

async function animationLogic(presentation, ctx) {
  const slide = addBase(presentation, ctx, "七、软件判断逻辑", "动画、搅拌与转料");
  addCard(slide, ctx, {
    title: "7.3 阀门和管线动画",
    body: "动画由当前物料判断结果生成，是模拟状态，不是现场阀门开关量的真实反馈。当前物料管线流动、入口阀门打开，其他保持静止或关闭。未按固定顺序操作时，动画可能与实际不一致。",
    left: 55, top: 120, width: 365, height: 440, accent: C.red, size: 18,
  });
  addCard(slide, ctx, {
    title: "7.4 搅拌状态",
    body: "不再根据重量推断。现场需增加继电器辅助触点、运行反馈传感器或其他可读取开关量。运行时显示动画，停止时动画停止，状态变化写入历史；信号异常时显示异常。",
    left: 457, top: 120, width: 365, height: 440, accent: C.green, size: 18,
  });
  addCard(slide, ctx, {
    title: "7.5 RC-5转料判断",
    body: "当RC-5重量下降，同时RC-5-1或RC-5-2重量上升时，软件辅助判断转料方向并显示对应管线动画。该功能需按实际转料速度、重量波动和时间关系现场标定。",
    left: 859, top: 120, width: 365, height: 440, accent: C.cyan, size: 18,
  });
  ctx.addText(slide, {
    text: "具体搅拌信号取得方式、接线方法和采集模块型号在单独的硬件改造方案中说明。",
    left: 150, top: 600, width: 980, height: 34,
    fontSize: 17, color: C.muted, typeface: FONT, align: "center",
  });
  return slide;
}

async function dataStorage(presentation, ctx) {
  const slide = addBase(presentation, ctx, "八、数据采集与存储", "本机数据闭环");
  addMetric(slide, ctx, { value: "1分钟", label: "默认读取周期", left: 70, top: 115, width: 235 });
  addMetric(slide, ctx, { value: "5分钟", label: "默认历史保存周期", left: 330, top: 115, width: 235, color: C.green });
  addMetric(slide, ctx, { value: "本机", label: "数据库存储位置", left: 590, top: 115, width: 235, color: C.cyan });
  addMetric(slide, ctx, { value: "自动", label: "通讯恢复后继续读取", left: 850, top: 115, width: 300, color: C.amber });
  addCard(slide, ctx, {
    title: "数据采集",
    body: "采集周期可由技术人员根据通讯情况调整；通讯异常时显示离线或异常；恢复后无需重启。",
    left: 70, top: 285, width: 340, height: 220,
  });
  addCard(slide, ctx, {
    title: "历史记录",
    body: "保存重量、温度、通讯质量、物料判断状态和搅拌反馈状态；系统时间以监控电脑时间为准。",
    left: 470, top: 285, width: 340, height: 220, accent: C.green,
  });
  addCard(slide, ctx, {
    title: "数据存储",
    body: "不依赖外部服务器和互联网；数据库支持定期备份；甲方应保证电脑供电并避免删除数据目录。",
    left: 870, top: 285, width: 340, height: 220, accent: C.cyan,
  });
  return slide;
}

async function implementation(presentation, ctx) {
  const slide = addBase(presentation, ctx, "九、实施方式", "四阶段实施");
  const stages = [
    ["第一阶段", "模拟数据及界面确认", "完成页面、模拟运行，确认编号、物料、布局、动画、趋势、记录与配方。\n成果：可独立运行的演示版本。"],
    ["第二阶段", "现场数据接入", "按硬件方案联调，配置重量、温度、搅拌点位，核对读数和通讯恢复。\n成果：8台反应釜真实数据接入。"],
    ["第三阶段", "工艺参数标定", "确认基准重量、判断阈值、稳定时间，核对物料与RC-5转料判断。\n成果：状态显示与正常生产基本一致。"],
    ["第四阶段", "试运行与交付", "连续试运行、修正问题、Windows安装、自启动、备份和操作培训。\n成果：软件正式交付使用。"],
  ];
  stages.forEach((stage, i) => {
    const left = 42 + i * 306;
    addPanel(slide, ctx, { left, top: 150, width: 280, height: 410, fill: i % 2 === 0 ? C.white : C.pale });
    ctx.addShape(slide, { left, top: 150, width: 280, height: 55, fill: i === 3 ? C.green : C.navy });
    ctx.addText(slide, {
      text: stage[0], left, top: 150, width: 280, height: 55,
      fontSize: 19, bold: true, color: C.white, typeface: FONT, align: "center", valign: "middle",
    });
    ctx.addText(slide, {
      text: stage[1], left: left + 20, top: 235, width: 240, height: 66,
      fontSize: 23, bold: true, color: C.navy, typeface: FONT, align: "center", valign: "middle",
    });
    ctx.addText(slide, {
      text: stage[2], left: left + 24, top: 325, width: 232, height: 195,
      fontSize: 17, color: C.ink, typeface: FONT,
    });
  });
  return slide;
}

async function delivery(presentation, ctx) {
  const slide = addBase(presentation, ctx, "十、交付内容与方案说明", "交付边界");
  addSectionLabel(slide, ctx, "计划交付内容");
  addNumberList(slide, ctx, [
    "反应釜监控系统安装程序",
    "软件运行文件及必要配置",
    "本地数据库",
    "初始反应釜、物料及配方配置",
  ], { left: 60, top: 145, width: 550, lineHeight: 82, fontSize: 20 });
  addNumberList(slide, ctx, [
    "软件操作说明",
    "数据备份说明",
    "现场通讯点位配置表",
    "项目验收确认资料",
  ], { left: 665, top: 145, width: 550, lineHeight: 82, fontSize: 20, accent: C.cyan });
  addPanel(slide, ctx, { left: 60, top: 505, width: 1155, height: 125, fill: C.pale });
  ctx.addText(slide, {
    text: "方案说明",
    left: 82, top: 525, width: 150, height: 32,
    fontSize: 20, bold: true, color: C.navy, typeface: FONT,
  });
  ctx.addText(slide, {
    text: "本方案作为软件功能确认、现场实施和后续验收的沟通依据。硬件改造、信号采集、现场接线和设备选型另行编制专项方案；本方案重点说明监控页面、数据记录、配方步骤和软件判断逻辑。",
    left: 82, top: 565, width: 1108, height: 52,
    fontSize: 17, color: C.ink, typeface: FONT,
  });
  return slide;
}
