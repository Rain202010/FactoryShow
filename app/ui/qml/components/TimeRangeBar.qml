import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root
    property int selectedHours: 1
    signal query(int hours)
    height: 74
    radius: 6
    color: "#FAFCFF"
    border.color: "#DCE7F6"

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: 22
        anchors.rightMargin: 18
        spacing: 0
        Text {
            text: "时间范围："
            color: "#2160BD"
            font.pixelSize: 14
            font.bold: true
            Layout.rightMargin: 8
        }
        Repeater {
            model: [
                ["最近1小时", 1],
                ["最近4小时", 4],
                ["最近12小时", 12],
                ["最近24小时", 24]
            ]
            Button {
                text: modelData[0]
                Layout.preferredWidth: 102
                Layout.preferredHeight: 42
                onClicked: {
                    root.selectedHours = modelData[1]
                    root.query(root.selectedHours)
                }
                background: Rectangle {
                    color: root.selectedHours === modelData[1] ? "#0D6FF1" : "white"
                    border.color: "#D3E0F3"
                    radius: 3
                }
                contentItem: Text {
                    text: parent.text
                    color: root.selectedHours === modelData[1] ? "white" : "#285DB1"
                    font.pixelSize: 14
                    horizontalAlignment: Text.AlignHCenter
                    verticalAlignment: Text.AlignVCenter
                }
            }
        }
        Item { Layout.fillWidth: true }
        Text { text: "开始时间："; color: "#2160BD"; font.bold: true }
        Rectangle {
            Layout.preferredWidth: 190; Layout.preferredHeight: 40
            color: "white"; border.color: "#CDDBF0"; radius: 4
            Text { anchors.centerIn: parent; text: "系统自动计算"; color: "#315EA8" }
        }
        Text { text: "  结束时间："; color: "#2160BD"; font.bold: true }
        Rectangle {
            Layout.preferredWidth: 190; Layout.preferredHeight: 40
            color: "white"; border.color: "#CDDBF0"; radius: 4
            Text { anchors.centerIn: parent; text: controller.clock; color: "#315EA8" }
        }
        Button {
            text: "查询"
            Layout.preferredWidth: 64
            Layout.preferredHeight: 42
            Layout.leftMargin: 10
            onClicked: root.query(root.selectedHours)
            background: Rectangle { color: "#0D6FF1"; radius: 5 }
            contentItem: Text {
                text: parent.text; color: "white"; font.bold: true
                horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter
            }
        }
    }
}
