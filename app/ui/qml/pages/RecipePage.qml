import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Item {
    id: root
    property int selectedRecipeId: 0
    property var selectedReactors: ({})
    ListModel { id: stepsModel }

    function materialIndex(code) {
        for (var i = 0; i < controller.materials.length; i++)
            if (controller.materials[i].code === code) return i
        return 0
    }
    function loadDetail() {
        var detail = controller.recipeDetail
        if (!detail || !detail.id) return
        selectedRecipeId = detail.id
        nameField.text = detail.name
        minTemp.text = detail.target_temp_min === null ? "" : detail.target_temp_min
        maxTemp.text = detail.target_temp_max === null ? "" : detail.target_temp_max
        selectedReactors = ({})
        for (var r = 0; r < detail.reactors.length; r++)
            selectedReactors[detail.reactors[r]] = true
        selectedReactors = Object.assign({}, selectedReactors)
        stepsModel.clear()
        for (var i = 0; i < detail.steps.length; i++) {
            var step = detail.steps[i]
            stepsModel.append({
                "materialCode": step.material_code,
                "weight": String(step.target_weight_kg),
                "duration": String(Math.round(step.target_duration_sec / 60))
            })
        }
    }
    function save() {
        var reactors = []
        for (var code in selectedReactors)
            if (selectedReactors[code]) reactors.push(code)
        var steps = []
        for (var i = 0; i < stepsModel.count; i++) {
            var row = stepsModel.get(i)
            steps.push({
                "material_code": row.materialCode,
                "target_weight_kg": Number(row.weight),
                "target_duration_sec": Math.max(1, Number(row.duration)) * 60,
                "tolerance_kg": 1.0
            })
        }
        controller.saveRecipe({
            "id": selectedRecipeId,
            "name": nameField.text,
            "target_temp_min": Number(minTemp.text),
            "target_temp_max": Number(maxTemp.text),
            "reactors": reactors,
            "steps": steps
        })
    }

    Rectangle { anchors.fill: parent; color: "#F6F9FD" }
    Text {
        x: 28; y: 22
        text: "▤  配方配置"
        color: "#1749A2"; font.pixelSize: 22; font.bold: true
    }
    Text {
        x: 190; y: 29
        text: "配置产品配方、加料流程及工艺参数"
        color: "#6280B4"; font.pixelSize: 14
    }

    Rectangle {
        id: leftPanel
        x: 24; y: 72; width: 298; height: parent.height - 92
        radius: 6; color: "white"; border.color: "#D8E4F4"
        Text { x: 24; y: 22; text: "配方列表（选择配方）"; color: "#1749A2"; font.pixelSize: 16; font.bold: true }
        Column {
            x: 12; y: 58; width: parent.width - 24; spacing: 1
            Repeater {
                model: controller.recipes
                Rectangle {
                    width: parent.width; height: 52; radius: 4
                    color: root.selectedRecipeId === modelData.id ? "#DCEAFF" : "#FBFCFE"
                    border.color: "#DFE7F2"
                    Text {
                        anchors.verticalCenter: parent.verticalCenter; x: 22
                        text: "△   " + modelData.name
                        color: "#1851AB"; font.pixelSize: 16; font.bold: root.selectedRecipeId === modelData.id
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: controller.loadRecipe(modelData.id)
                    }
                }
            }
        }
        Text { x: 24; y: 235; text: "固定物料列表"; color: "#1749A2"; font.pixelSize: 16; font.bold: true }
        ListView {
            x: 12; y: 270; width: parent.width - 24; height: parent.height - 315
            clip: true
            model: controller.materials
            delegate: Rectangle {
                width: parent.width; height: 39; color: "white"; border.color: "#E0E8F3"
                Text { x: 12; anchors.verticalCenter: parent.verticalCenter; text: (index + 1); color: "#2455A6" }
                Text { x: 50; anchors.verticalCenter: parent.verticalCenter; text: modelData.display_name; color: "#1749A2"; font.pixelSize: 14 }
                Text { anchors.right: parent.right; anchors.rightMargin: 14; anchors.verticalCenter: parent.verticalCenter; text: "⌕"; color: "#4C7CC8" }
            }
        }
    }

    Rectangle {
        id: infoPanel
        x: 344; y: 72; width: parent.width - 368; height: 270
        radius: 6; color: "white"; border.color: "#D8E4F4"
        Text { x: 26; y: 22; text: "▤  配方信息"; color: "#1749A2"; font.pixelSize: 18; font.bold: true }
        Text { x: 26; y: 76; text: "配方名称"; color: "#1749A2"; font.bold: true }
        TextField {
            id: nameField; x: 26; y: 102; width: 382; height: 44
            color: "#1749A2"; background: Rectangle { color: "white"; border.color: "#C9D9EF"; radius: 5 }
        }
        Text { x: 26; y: 164; text: "目标温度范围"; color: "#1749A2"; font.bold: true }
        TextField {
            id: minTemp; x: 26; y: 190; width: 164; height: 44
            validator: DoubleValidator {}
            color: "#1749A2"; background: Rectangle { color: "white"; border.color: "#C9D9EF"; radius: 5 }
        }
        Text { x: 202; y: 202; text: "°C  ~"; color: "#1749A2"; font.bold: true }
        TextField {
            id: maxTemp; x: 252; y: 190; width: 164; height: 44
            validator: DoubleValidator {}
            color: "#1749A2"; background: Rectangle { color: "white"; border.color: "#C9D9EF"; radius: 5 }
        }
        Rectangle { x: 446; y: 72; width: 1; height: 168; color: "#D8E4F4" }
        Text { x: 476; y: 76; text: "适用反应釜"; color: "#1749A2"; font.bold: true }
        Grid {
            x: 476; y: 108; columns: 4; rowSpacing: 14; columnSpacing: 16
            Repeater {
                model: controller.reactorDefinitions
                CheckBox {
                    text: modelData.code; width: 126
                    checked: Boolean(root.selectedReactors[modelData.code])
                    onToggled: {
                        root.selectedReactors[modelData.code] = checked
                        root.selectedReactors = Object.assign({}, root.selectedReactors)
                    }
                    contentItem: Text {
                        leftPadding: 30; text: parent.text; color: "#1749A2"; font.pixelSize: 14
                        verticalAlignment: Text.AlignVCenter
                    }
                }
            }
        }
    }

    Rectangle {
        x: 344; y: 356; width: parent.width - 368; height: parent.height - 376
        radius: 6; color: "white"; border.color: "#D8E4F4"
        Text { x: 26; y: 20; text: "▤  加料流程配置"; color: "#1749A2"; font.pixelSize: 18; font.bold: true }
        Rectangle {
            x: 26; y: 58; width: parent.width - 52; height: 50
            color: "#F5F8FD"; border.color: "#D8E4F4"
            Row {
                anchors.fill: parent
                Repeater {
                    model: ["步骤", "物料", "加料重量（kg）", "加料时间", "操作"]
                    Text {
                        width: parent.width / 5; height: parent.height; text: modelData
                        color: "#2455A6"; font.bold: true
                        horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter
                    }
                }
            }
        }
        ListView {
            id: stepsList
            x: 26; y: 108; width: parent.width - 52; height: parent.height - 190
            model: stepsModel; clip: true
            delegate: Rectangle {
                width: stepsList.width; height: 61; color: "white"; border.color: "#E0E8F3"
                Text { width: parent.width / 5; height: parent.height; text: index + 1; color: "#1749A2"; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
                ComboBox {
                    x: parent.width / 5 + 22; y: 10; width: parent.width / 5 - 44; height: 41
                    model: controller.materials; textRole: "display_name"; valueRole: "code"
                    Component.onCompleted: currentIndex = root.materialIndex(materialCode)
                    onActivated: stepsModel.setProperty(index, "materialCode", currentValue)
                }
                TextField {
                    x: parent.width * 2 / 5 + 22; y: 10; width: parent.width / 5 - 44; height: 41
                    text: weight; validator: DoubleValidator { bottom: 0.01 }
                    onEditingFinished: stepsModel.setProperty(index, "weight", text)
                }
                TextField {
                    x: parent.width * 3 / 5 + 22; y: 10; width: parent.width / 5 - 44; height: 41
                    text: duration; validator: IntValidator { bottom: 1 }
                    onEditingFinished: stepsModel.setProperty(index, "duration", text)
                }
                Button {
                    x: parent.width * 4 / 5 + 35; y: 10; width: 90; height: 41
                    text: "删除"; onClicked: stepsModel.remove(index)
                    contentItem: Text { text: parent.text; color: "#EF3E36"; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
                    background: Rectangle { color: "transparent" }
                }
            }
        }
        Button {
            x: 26; anchors.bottom: parent.bottom; anchors.bottomMargin: 16
            width: 160; height: 48; text: "＋  新增步骤"
            onClicked: stepsModel.append({"materialCode": "H2O", "weight": "10", "duration": "5"})
            background: Rectangle { color: "white"; border.color: "#1671F2"; border.width: 1; radius: 5 }
            contentItem: Text { text: parent.text; color: "#1763C6"; font.bold: true; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
        }
        Button {
            anchors.right: parent.right; anchors.rightMargin: 26
            anchors.bottom: parent.bottom; anchors.bottomMargin: 16
            width: 160; height: 48; text: "▣  保存配方"
            onClicked: root.save()
            background: Rectangle { color: "#0D6FF1"; radius: 5 }
            contentItem: Text { text: parent.text; color: "white"; font.bold: true; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
        }
    }

    Connections {
        target: controller
        function onRecipeDetailChanged() { root.loadDetail() }
    }
    Component.onCompleted: {
        if (controller.recipes.length > 0) controller.loadRecipe(controller.recipes[0].id)
    }
}
