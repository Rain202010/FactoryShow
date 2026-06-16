import QtQuick
import QtQuick.Controls
import "../components"

Item {
    id: root
    property string selectedCode: "RC-25-1"
    property string recordType: "weight"
    property var resultData: ({ rows: [], maximum: "-", minimum: "-", average: "-" })

    function refresh() {
        resultData = controller.queryRecords(selectedCode, range.selectedHours, recordType)
    }
    Rectangle { anchors.fill: parent; color: "#F6F9FD" }
    ReactorSidebar {
        x: 16; y: 18; height: parent.height - 36
        selectedCode: root.selectedCode
        onSelected: function(code) { root.selectedCode = code; root.refresh() }
    }
    TimeRangeBar {
        id: range
        x: 232; y: 18; width: parent.width - 248
        onQuery: function(hours) { root.refresh() }
    }
    Rectangle {
        x: 232; y: 104; width: parent.width - 248; height: parent.height - 122
        radius: 7; color: "white"; border.color: "#D8E4F4"
        Row {
            x: 22; y: 20; spacing: 14
            Repeater {
                model: [["重量记录", "weight"], ["温度记录", "temperature"], ["搅拌记录", "mixing"]]
                Button {
                    text: modelData[0]; width: 116; height: 48
                    onClicked: { root.recordType = modelData[1]; root.refresh() }
                    background: Rectangle {
                        radius: 5
                        color: root.recordType === modelData[1] ? "#0D6FF1" : "white"
                        border.color: "#D3E0F3"
                    }
                    contentItem: Text {
                        text: parent.text
                        color: root.recordType === modelData[1] ? "white" : "#285DB1"
                        font.pixelSize: 16; font.bold: true
                        horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter
                    }
                }
            }
        }
        Row {
            anchors.right: parent.right; anchors.rightMargin: 26; y: 34; spacing: 30
            Text { text: "最大值：" + root.resultData.maximum; color: "#1749A2"; font.bold: true }
            Text { text: "最小值：" + root.resultData.minimum; color: "#1749A2"; font.bold: true }
            Text { text: "平均值：" + root.resultData.average; color: "#1749A2"; font.bold: true }
        }
        Rectangle {
            x: 22; y: 88; width: parent.width - 44; height: 52
            color: "#F6F9FE"; border.color: "#D7E3F3"
            Row {
                anchors.fill: parent
                Repeater {
                    model: ["序号", "记录时间", root.recordType === "temperature" ? "温度（°C）" :
                            (root.recordType === "mixing" ? "搅拌状态" : "重量（kg）"), "状态"]
                    Text {
                        width: (parent.width) / 4
                        height: parent.height
                        text: modelData; color: "#2455A6"; font.pixelSize: 15; font.bold: true
                        horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter
                    }
                }
            }
        }
        ListView {
            id: list
            x: 22; y: 140; width: parent.width - 44; height: parent.height - 220
            clip: true
            model: root.resultData.rows
            delegate: Rectangle {
                width: list.width; height: 53
                color: index % 2 === 0 ? "white" : "#FBFCFF"
                border.color: "#E1E9F5"
                Row {
                    anchors.fill: parent
                    Text { width: parent.width / 4; text: modelData.index; color: "#1749A2"; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
                    Text { width: parent.width / 4; text: modelData.time; color: "#1749A2"; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
                    Text { width: parent.width / 4; text: modelData.value; color: "#1749A2"; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
                    Text { width: parent.width / 4; text: modelData.status; color: "#1474EC"; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter; font.bold: true }
                }
            }
        }
        Text {
            x: 24; anchors.bottom: parent.bottom; anchors.bottomMargin: 24
            text: "共 " + root.resultData.rows.length + " 条记录"
            color: "#1749A2"; font.bold: true
        }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom; anchors.bottomMargin: 18
            spacing: 10
            Repeater {
                model: ["上一页", "1", "2", "3", "下一页"]
                Rectangle {
                    width: modelData.length > 2 ? 72 : 42; height: 40; radius: 4
                    color: modelData === "1" ? "#0D6FF1" : "white"
                    border.color: "#D3E0F3"
                    Text { anchors.centerIn: parent; text: modelData; color: modelData === "1" ? "white" : "#285DB1" }
                }
            }
        }
    }
    Component.onCompleted: refresh()
}
