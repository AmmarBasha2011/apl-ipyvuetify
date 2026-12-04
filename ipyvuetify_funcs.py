"""مولّد تلقائياً — مكتبة ipyvuetify لـ APL.

مكتبة ipyvuetify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipyvuetify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYVUETIFY_FUNCS = {
    "يبيفويتيفي_ثيميس_ثيم": "ipyvuetify.Themes.Theme",
    "يبيفويتيفي_ثيميس_ثيم_كولورس": "ipyvuetify.Themes.ThemeColors",
    "يبيفويتيفي_ثيميس_ثيميس": "ipyvuetify.Themes.Themes",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_بروسيس_ميساجيس": "ipyvuetify.extra.file_input.process_messages",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_حمّل_تيمبلات": "ipyvuetify.extra.file_input.load_template",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف": "ipyvuetify.extra.file_input.ClientSideFile",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف_ابحث": "ipyvuetify.extra.file_input.ClientSideFile.seek",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف_تيل": "ipyvuetify.extra.file_input.ClientSideFile.tell",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف_ريدابل": "ipyvuetify.extra.file_input.ClientSideFile.readable",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف_ريدال": "ipyvuetify.extra.file_input.ClientSideFile.readall",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف_ريدينتو": "ipyvuetify.extra.file_input.ClientSideFile.readinto",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف_سيكابل": "ipyvuetify.extra.file_input.ClientSideFile.seekable",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_كلينت_سيد_ملف_هاندل_مقطع": "ipyvuetify.extra.file_input.ClientSideFile.handle_chunk",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_ملف_ينبوت": "ipyvuetify.extra.file_input.FileInput",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_ملف_ينبوت_امسح": "ipyvuetify.extra.file_input.FileInput.clear",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_ملف_ينبوت_جلب_فيليس": "ipyvuetify.extra.file_input.FileInput.get_files",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_ملف_ينبوت_حدّث_إحصاءات": "ipyvuetify.extra.file_input.FileInput.update_stats",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_ملف_ينبوت_ريسيت_إحصاءات": "ipyvuetify.extra.file_input.FileInput.reset_stats",
    "يبيفويتيفي_يكسترا_ملف_ينبوت_ملف_ينبوت_فوي_وبلود": "ipyvuetify.extra.file_input.FileInput.vue_upload",
}

IPYVUETIFY_CONSTS = {
}

IMPORT_MODULES = ['ipyvuetify', 'ipyvuetify.Html', 'ipyvuetify.Themes', 'ipyvuetify.VuetifyTemplate', 'ipyvuetify.extra.file_input', 'ipyvuetify.generated.Alert', 'ipyvuetify.generated.App', 'ipyvuetify.generated.AppBar', 'ipyvuetify.generated.AppBarNavIcon', 'ipyvuetify.generated.Autocomplete', 'ipyvuetify.generated.Avatar', 'ipyvuetify.generated.Badge', 'ipyvuetify.generated.Banner', 'ipyvuetify.generated.BottomNavigation', 'ipyvuetify.generated.BottomSheet', 'ipyvuetify.generated.Breadcrumbs', 'ipyvuetify.generated.BreadcrumbsDivider', 'ipyvuetify.generated.BreadcrumbsItem', 'ipyvuetify.generated.Btn', 'ipyvuetify.generated.BtnToggle', 'ipyvuetify.generated.Calendar', 'ipyvuetify.generated.CalendarDaily', 'ipyvuetify.generated.CalendarMonthly', 'ipyvuetify.generated.CalendarWeekly', 'ipyvuetify.generated.Card', 'ipyvuetify.generated.CardActions', 'ipyvuetify.generated.CardSubtitle', 'ipyvuetify.generated.CardText', 'ipyvuetify.generated.CardTitle', 'ipyvuetify.generated.Carousel', 'ipyvuetify.generated.CarouselItem', 'ipyvuetify.generated.CarouselReverseTransition', 'ipyvuetify.generated.CarouselTransition', 'ipyvuetify.generated.Checkbox', 'ipyvuetify.generated.Chip', 'ipyvuetify.generated.ChipGroup', 'ipyvuetify.generated.Col', 'ipyvuetify.generated.ColorPicker', 'ipyvuetify.generated.ColorPickerCanvas', 'ipyvuetify.generated.ColorPickerSwatches', 'ipyvuetify.generated.Combobox', 'ipyvuetify.generated.Container', 'ipyvuetify.generated.Content', 'ipyvuetify.generated.Counter', 'ipyvuetify.generated.Data', 'ipyvuetify.generated.DataFooter', 'ipyvuetify.generated.DataIterator', 'ipyvuetify.generated.DataTable', 'ipyvuetify.generated.DataTableHeader', 'ipyvuetify.generated.DatePicker', 'ipyvuetify.generated.DatePickerDateTable', 'ipyvuetify.generated.DatePickerHeader', 'ipyvuetify.generated.DatePickerMonthTable', 'ipyvuetify.generated.DatePickerTitle', 'ipyvuetify.generated.DatePickerYears', 'ipyvuetify.generated.Dialog', 'ipyvuetify.generated.DialogBottomTransition', 'ipyvuetify.generated.DialogTransition', 'ipyvuetify.generated.Divider', 'ipyvuetify.generated.EditDialog', 'ipyvuetify.generated.ExpandTransition', 'ipyvuetify.generated.ExpandXTransition', 'ipyvuetify.generated.ExpansionPanel', 'ipyvuetify.generated.ExpansionPanelContent', 'ipyvuetify.generated.ExpansionPanelHeader', 'ipyvuetify.generated.ExpansionPanels', 'ipyvuetify.generated.FabTransition', 'ipyvuetify.generated.FadeTransition', 'ipyvuetify.generated.FileInput', 'ipyvuetify.generated.Flex', 'ipyvuetify.generated.Footer', 'ipyvuetify.generated.Form', 'ipyvuetify.generated.Hover', 'ipyvuetify.generated.Icon', 'ipyvuetify.generated.Img', 'ipyvuetify.generated.Input', 'ipyvuetify.generated.Item', 'ipyvuetify.generated.ItemGroup', 'ipyvuetify.generated.Label', 'ipyvuetify.generated.Layout', 'ipyvuetify.generated.Lazy', 'ipyvuetify.generated.List', 'ipyvuetify.generated.ListGroup', 'ipyvuetify.generated.ListItem', 'ipyvuetify.generated.ListItemAction', 'ipyvuetify.generated.ListItemActionText', 'ipyvuetify.generated.ListItemAvatar', 'ipyvuetify.generated.ListItemContent', 'ipyvuetify.generated.ListItemGroup', 'ipyvuetify.generated.ListItemIcon', 'ipyvuetify.generated.ListItemSubtitle', 'ipyvuetify.generated.ListItemTitle', 'ipyvuetify.generated.Menu', 'ipyvuetify.generated.MenuTransition', 'ipyvuetify.generated.Messages', 'ipyvuetify.generated.NavigationDrawer', 'ipyvuetify.generated.OverflowBtn', 'ipyvuetify.generated.Overlay', 'ipyvuetify.generated.Pagination', 'ipyvuetify.generated.Parallax', 'ipyvuetify.generated.Picker', 'ipyvuetify.generated.ProgressCircular', 'ipyvuetify.generated.ProgressLinear', 'ipyvuetify.generated.Radio', 'ipyvuetify.generated.RadioGroup', 'ipyvuetify.generated.RangeSlider', 'ipyvuetify.generated.Rating', 'ipyvuetify.generated.Responsive', 'ipyvuetify.generated.Row', 'ipyvuetify.generated.ScaleTransition', 'ipyvuetify.generated.ScrollXReverseTransition', 'ipyvuetify.generated.ScrollXTransition', 'ipyvuetify.generated.ScrollYReverseTransition', 'ipyvuetify.generated.ScrollYTransition', 'ipyvuetify.generated.Select', 'ipyvuetify.generated.Sheet', 'ipyvuetify.generated.SimpleCheckbox', 'ipyvuetify.generated.SimpleTable', 'ipyvuetify.generated.SkeletonLoader', 'ipyvuetify.generated.SlideGroup', 'ipyvuetify.generated.SlideItem', 'ipyvuetify.generated.SlideXReverseTransition', 'ipyvuetify.generated.SlideXTransition', 'ipyvuetify.generated.SlideYReverseTransition', 'ipyvuetify.generated.SlideYTransition', 'ipyvuetify.generated.Slider', 'ipyvuetify.generated.Snackbar', 'ipyvuetify.generated.Spacer', 'ipyvuetify.generated.Sparkline', 'ipyvuetify.generated.SpeedDial', 'ipyvuetify.generated.Stepper', 'ipyvuetify.generated.StepperContent', 'ipyvuetify.generated.StepperHeader', 'ipyvuetify.generated.StepperItems', 'ipyvuetify.generated.StepperStep', 'ipyvuetify.generated.Subheader', 'ipyvuetify.generated.Switch', 'ipyvuetify.generated.SystemBar', 'ipyvuetify.generated.Tab', 'ipyvuetify.generated.TabItem', 'ipyvuetify.generated.TabReverseTransition', 'ipyvuetify.generated.TabTransition', 'ipyvuetify.generated.TableOverflow', 'ipyvuetify.generated.Tabs', 'ipyvuetify.generated.TabsItems', 'ipyvuetify.generated.TabsSlider', 'ipyvuetify.generated.Text', 'ipyvuetify.generated.TextField', 'ipyvuetify.generated.Textarea', 'ipyvuetify.generated.ThemeProvider', 'ipyvuetify.generated.TimePicker', 'ipyvuetify.generated.TimePickerClock', 'ipyvuetify.generated.TimePickerTitle', 'ipyvuetify.generated.Timeline', 'ipyvuetify.generated.TimelineItem', 'ipyvuetify.generated.Toolbar', 'ipyvuetify.generated.ToolbarItems', 'ipyvuetify.generated.ToolbarTitle', 'ipyvuetify.generated.Tooltip', 'ipyvuetify.generated.Treeview', 'ipyvuetify.generated.TreeviewNode', 'ipyvuetify.generated.VirtualTable', 'ipyvuetify.generated.VuetifyWidget', 'ipyvuetify.generated.Window', 'ipyvuetify.generated.WindowItem']
IMPORT_CHECK = r"(?<![\w.])(?:ipyvuetify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYVUETIFY_HELP = [
    "# ipyvuetify - مكتبة ipyvuetify للغة APL",
]

_IPYVUETIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipyvuetify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYVUETIFY_CONSTS:
        return IPYVUETIFY_CONSTS[word]
    if word in IPYVUETIFY_FUNCS:
        return IPYVUETIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYVUETIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYVUETIFY_TOKEN.sub(_ipyvuetify_replace, text)
