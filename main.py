from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.network.urlrequest import UrlRequest

# This KV_STRING has been completely restructured to fix the layout issues.
KV_STRING = '''
MDBoxLayout:
    orientation: 'vertical'

    MDTopAppBar:
        title: "BINTELLIGENCE"
        specific_text: "SMART WASTE SEGREGATION"
        left_action_items: [["power-plug-outline"]]
        right_action_items: [["account-circle-outline", lambda x: app.profile_callback()]]
        elevation: 2

    MDBottomNavigation:
        panel_color: "#fafafa"
        selected_color_background: "green"
        text_color_active: "green"

        MDBottomNavigationItem:
            name: 'dashboard_screen'
            text: 'Dashboard'
            icon: 'view-dashboard'

            ScrollView:
                MDBoxLayout:
                    orientation: 'vertical'
                    padding: "16dp"
                    spacing: "16dp"
                    adaptive_height: True

                    MDCard:
                        style: "filled"
                        md_bg_color: "#c8e6c9"
                        padding: "16dp"
                        radius: [15]
                        orientation: 'vertical'
                        size_hint_y: None
                        height: "100dp"
                        
                        MDLabel:
                            id: welcome_label
                            text: "HELLO USER!"
                            font_style: "H5"
                            bold: True
                            size_hint_y: None
                            height: self.texture_size[1]
                        MDLabel:
                            text: "Let's segregate some waste today!"
                            size_hint_y: None
                            height: self.texture_size[1]

                    MDCard:
                        style: "filled"
                        md_bg_color: "#fff9c4"
                        padding: "16dp"
                        radius: [15]
                        orientation: 'vertical'
                        size_hint_y: None
                        height: "100dp"
                        MDLabel:
                            id: points_label
                            text: "0 POINTS"
                            font_style: "H4"
                            halign: "center"
                            bold: True
                        MDLabel:
                            text: "Start segregating to earn points!"
                            halign: "center"
                            font_style: "Caption"

                    MDGridLayout:
                        cols: 2
                        spacing: "16dp"
                        size_hint_y: None
                        height: "200dp" 

                        MDCard:
                            orientation: 'vertical'
                            style: "filled"
                            md_bg_color: "#fff9c4"
                            padding: "12dp"
                            radius: [15]
                            MDLabel:
                                text: "TODAY'S WASTE"
                                font_style: "Caption"
                            MDLabel:
                                id: todays_waste_label
                                text: "0.0kg"
                                font_style: "H6"
                        MDCard:
                            orientation: 'vertical'
                            style: "filled"
                            md_bg_color: "#c8e6c9"
                            padding: "12dp"
                            radius: [15]
                            MDLabel:
                                text: "BIO WASTE"
                                font_style: "Caption"
                            MDLabel:
                                id: bio_waste_label
                                text: "0.0kg"
                                font_style: "H6"
                        MDCard:
                            orientation: 'vertical'
                            style: "filled"
                            md_bg_color: "#bbdefb"
                            padding: "12dp"
                            radius: [15]
                            MDLabel:
                                text: "BIOGAS EST."
                                font_style: "Caption"
                            MDLabel:
                                id: biogas_est_label
                                text: "0.00m³"
                                font_style: "H6"
                        MDCard:
                            orientation: 'vertical'
                            style: "filled"
                            md_bg_color: "#e1bee7"
                            padding: "12dp"
                            radius: [15]
                            MDLabel:
                                text: "ITEMS"
                                font_style: "Caption"
                            MDLabel:
                                id: items_label
                                text: "0"
                                font_style: "H6"

                    MDLabel:
                        text: "BIN STATUS"
                        font_style: "H6"
                        size_hint_y: None
                        height: self.texture_size[1]
                        padding: ("16dp", "16dp")

                    MDCard:
                        orientation: 'vertical'
                        style: "elevated"
                        padding: "16dp"
                        spacing: "8dp"
                        radius: [15]
                        size_hint_y: None
                        height: "220dp"
                        MDBoxLayout:
                            size_hint_y: None
                            height: "40dp"
                            MDLabel:
                                text: "MAIN CAMPUS"
                                bold: True
                            MDChip:
                                text: "ACTIVE"
                                md_bg_color: "#c8e6c9"
                                pos_hint: {"center_y": .5}
                        MDLabel:
                            text: "BIODEGRADABLE"
                            font_style: "Caption"
                            size_hint_y: None
                            height: self.texture_size[1]
                        MDProgressBar:
                            id: wet_bin_progress
                            value: 45
                        MDLabel:
                            id: wet_bin_label
                            text: "45% FULL"
                            halign: "right"
                            font_style: "Caption"
                            size_hint_y: None
                            height: self.texture_size[1]
                        MDSeparator:
                            height: "1dp"
                        MDLabel:
                            text: "NON-BIODEGRADABLE"
                            font_style: "Caption"
                            size_hint_y: None
                            height: self.texture_size[1]
                        MDProgressBar:
                            id: dry_bin_progress
                            value: 60
                        MDLabel:
                            id: dry_bin_label
                            text: "60% FULL"
                            halign: "right"
                            font_style: "Caption"
                            size_hint_y: None
                            height: self.texture_size[1]

        MDBottomNavigationItem:
            name: 'leaderboard_screen'
            text: 'Leaderboard'
            icon: 'trophy-variant'
            MDLabel:
                text: 'Leaderboard coming soon'
                halign: 'center'

        MDBottomNavigationItem:
            name: 'impact_screen'
            text: 'Impact'
            icon: 'leaf'
            MDLabel:
                text: 'Impact tracking coming soon'
                halign: 'center'
        
        MDBottomNavigationItem:
            name: 'notifications_screen'
            text: 'Notifications'
            icon: 'bell'
            MDLabel:
                text: 'Notifications coming soon'
                halign: 'center'
'''

class BintelligenceApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Green"
        self.theme_cls.accent_palette = "Orange"
        return Builder.load_string(KV_STRING)

    def on_start(self):
        self.get_server_status()

    def get_server_status(self):
        server_url = "http://10.3.186.97:5000/get_status" # Make sure this is your correct IP
        try:
            UrlRequest(server_url, 
                       on_success=self.on_request_success, 
                       on_failure=self.on_request_failure, 
                       on_error=self.on_request_error,
                       timeout=5)
        except Exception as e:
            print(f"Error creating UrlRequest: {e}")
            self.on_request_error(None, e)

    def on_request_success(self, request, result):
        self.root.ids.welcome_label.text = f"HELLO {result.get('user_name', 'USER').upper()}!"
        self.root.ids.points_label.text = f"{result.get('user_points', 0)} POINTS"
        self.root.ids.todays_waste_label.text = f"{result.get('todays_waste_kg', 0.0):.1f}kg"
        self.root.ids.bio_waste_label.text = f"{result.get('bio_waste_kg', 0.0):.1f}kg"
        self.root.ids.biogas_est_label.text = f"{result.get('biogas_m3', 0.00):.2f}m³"
        self.root.ids.items_label.text = str(result.get('items_count', 0))

        wet_level = result.get('wet_bin_level', 0)
        self.root.ids.wet_bin_progress.value = wet_level
        self.root.ids.wet_bin_label.text = f"{wet_level}% FULL"
        
        dry_level = result.get('dry_bin_level', 0)
        self.root.ids.dry_bin_progress.value = dry_level
        self.root.ids.dry_bin_label.text = f"{dry_level}% FULL"

    def on_request_failure(self, request, result):
        print(f"Server offline or bad connection: {result}")
        self.root.ids.welcome_label.text = "Error: Server offline"

    def on_request_error(self, request, error):
        print(f"Request Error: {error}")
        self.root.ids.welcome_label.text = "Error: Check IP Address"

    def profile_callback(self):
        print("Profile button pressed")

if __name__ == "__main__":
    BintelligenceApp().run()
