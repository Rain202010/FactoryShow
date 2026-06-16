import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root
    property int currentPage: 0
    signal navigate(int page)
    height: 92
    gradient: Gradient {
        GradientStop { position: 0.0; color: "#0747B6" }
        GradientStop { position: 0.55; color: "#075AD4" }
        GradientStop { position: 1.0; color: "#083B91" }
    }

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: 22
        anchors.rightMargin: 24
        spacing: 18

        Rectangle {
            Layout.preferredWidth: 44
            Layout.preferredHeight: 44
            radius: 4
            color: "transparent"
            border.width: 4
            border.color: "white"
            rotation: 30
            Rectangle {
                anchors.centerIn: parent
                width: 21
                height: 21
                color: "transparent"
                border.width: 3
                border.color: "white"
            }
        }

        Text {
            text: "反应釜监控"
            color: "white"
            font.pixelSize: 35
            font.bold: true
        }
        Text {
            text: "山西虎跃电子科技有限公司"
            color: "#EAF3FF"
            font.pixelSize: 18
            Layout.leftMargin: 10
        }
        Item { Layout.fillWidth: true }

        Row {
            spacing: 0
            Button {
                text: "1-5号反应釜"
                width: 150
                height: 58
                onClicked: root.navigate(0)
                background: Rectangle {
                    radius: 10
                    color: root.currentPage === 0 ? "white" : "transparent"
                    border.color: "#9DC6FA"
                }
                contentItem: Text {
                    text: parent.text
                    color: root.currentPage === 0 ? "#164BAC" : "white"
                    font.pixelSize: 20
                    font.bold: true
                    horizontalAlignment: Text.AlignHCenter
                    verticalAlignment: Text.AlignVCenter
                }
            }
            Button {
                text: "1-3号反应釜"
                width: 150
                height: 58
                onClicked: root.navigate(1)
                background: Rectangle {
                    radius: 10
                    color: root.currentPage === 1 ? "white" : "transparent"
                    border.color: "#9DC6FA"
                }
                contentItem: Text {
                    text: parent.text
                    color: root.currentPage === 1 ? "#164BAC" : "white"
                    font.pixelSize: 20
                    font.bold: true
                    horizontalAlignment: Text.AlignHCenter
                    verticalAlignment: Text.AlignVCenter
                }
            }
        }

        Item { Layout.fillWidth: true }
        NavButton {
            text: "趋势"
            iconText: "⌁"
            selected: root.currentPage === 2
            onClicked: root.navigate(2)
        }
        NavButton {
            text: "记录"
            iconText: "▤"
            selected: root.currentPage === 3
            onClicked: root.navigate(3)
        }
        NavButton {
            text: "配方"
            iconText: "△"
            selected: root.currentPage === 4
            onClicked: root.navigate(4)
        }

        Column {
            Layout.preferredWidth: 190
            spacing: 8
            Text {
                width: parent.width
                text: controller.clock
                color: "white"
                font.pixelSize: 15
                horizontalAlignment: Text.AlignRight
            }
            Row {
                anchors.right: parent.right
                spacing: 8
                Rectangle {
                    width: 14
                    height: 14
                    radius: 7
                    color: controller.communicationStatus === "正常" ? "#31C45B" : "#F15B5B"
                }
                Text {
                    text: "通讯" + controller.communicationStatus
                    color: "white"
                    font.pixelSize: 15
                }
            }
        }
    }
}
