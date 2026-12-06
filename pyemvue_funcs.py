"""مولّد تلقائياً — مكتبة pyemvue لـ APL.

مكتبة pyemvue للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyemvue، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEMVUE_FUNCS = {
    "بيمفوي_اوث_اوث": "pyemvue.auth.Auth",
    "بيمفوي_اوث_اوث_جلب_وسيرنام": "pyemvue.auth.Auth.get_username",
    "بيمفوي_اوث_اوث_ريفريش_توكينس": "pyemvue.auth.Auth.refresh_tokens",
    "بيمفوي_اوث_اوث_ريكويست": "pyemvue.auth.Auth.request",
    "بيمفوي_اوث_سيمولاتيد_اوث": "pyemvue.auth.SimulatedAuth",
    "بيمفوي_اوث_سيمولاتيد_اوث_جلب_وسيرنام": "pyemvue.auth.SimulatedAuth.get_username",
    "بيمفوي_اوث_سيمولاتيد_اوث_ريفريش_توكينس": "pyemvue.auth.SimulatedAuth.refresh_tokens",
    "بيمفوي_اوث_سيمولاتيد_اوث_ريكويست": "pyemvue.auth.SimulatedAuth.request",
    "بيمفوي_بيمفوي_بي_يم_فوي": "pyemvue.pyemvue.PyEmVue",
    "بيمفوي_بيمفوي_بي_يم_فوي_بوبولات_ديفيك_بروبيرتيس": "pyemvue.pyemvue.PyEmVue.populate_device_properties",
    "بيمفوي_بيمفوي_بي_يم_فوي_بوست_يفس_كونترول": "pyemvue.pyemvue.PyEmVue.post_evse_control",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_اوتليتس": "pyemvue.pyemvue.PyEmVue.get_outlets",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_بيك_ديماند_إعداد": "pyemvue.pyemvue.PyEmVue.get_peak_demand_config",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_بيك_ديماند_مونيتورس": "pyemvue.pyemvue.PyEmVue.get_peak_demand_monitors",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_تشارت_وساج": "pyemvue.pyemvue.PyEmVue.get_chart_usage",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_تشارجيرس": "pyemvue.pyemvue.PyEmVue.get_chargers",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_تشانيل_أنواع": "pyemvue.pyemvue.PyEmVue.get_channel_types",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_تشانيلس": "pyemvue.pyemvue.PyEmVue.get_channels",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_ديفيسيس": "pyemvue.pyemvue.PyEmVue.get_devices",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_ديفيسيس_ستاتوس": "pyemvue.pyemvue.PyEmVue.get_devices_status",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_ديفيسيس_ف_1": "pyemvue.pyemvue.PyEmVue.get_devices_v1",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_ديفيك_قائمة_وساج": "pyemvue.pyemvue.PyEmVue.get_device_list_usage",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_ديفيك_قائمة_وساج_ف_1": "pyemvue.pyemvue.PyEmVue.get_device_list_usage_v1",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_سيتيس": "pyemvue.pyemvue.PyEmVue.get_sites",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_فيهيكل_ستاتوس": "pyemvue.pyemvue.PyEmVue.get_vehicle_status",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_فيهيكليس": "pyemvue.pyemvue.PyEmVue.get_vehicles",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_كورينت_شهر_بيك_ديماند": "pyemvue.pyemvue.PyEmVue.get_current_month_peak_demand",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_كوستومير_ديتيلس": "pyemvue.pyemvue.PyEmVue.get_customer_details",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_يفس_كونترول": "pyemvue.pyemvue.PyEmVue.get_evse_control",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_يفسيس": "pyemvue.pyemvue.PyEmVue.get_evses",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_يكسيس_جينيراتيون": "pyemvue.pyemvue.PyEmVue.get_excess_generation",
    "بيمفوي_بيمفوي_بي_يم_فوي_جلب_يكسيس_جينيراتيون_مونيتورس": "pyemvue.pyemvue.PyEmVue.get_excess_generation_monitors",
    "بيمفوي_بيمفوي_بي_يم_فوي_حدّث_اوتليت": "pyemvue.pyemvue.PyEmVue.update_outlet",
    "بيمفوي_بيمفوي_بي_يم_فوي_حدّث_تشارجير": "pyemvue.pyemvue.PyEmVue.update_charger",
    "بيمفوي_بيمفوي_بي_يم_فوي_حدّث_تشانيل": "pyemvue.pyemvue.PyEmVue.update_channel",
    "بيمفوي_بيمفوي_بي_يم_فوي_دون_فور_مينتينانك": "pyemvue.pyemvue.PyEmVue.down_for_maintenance",
    "بيمفوي_بيمفوي_بي_يم_فوي_ضبط_بيك_ديماند_إعداد": "pyemvue.pyemvue.PyEmVue.set_peak_demand_config",
    "بيمفوي_بيمفوي_بي_يم_فوي_ضبط_يفس_حالة": "pyemvue.pyemvue.PyEmVue.set_evse_state",
    "بيمفوي_بيمفوي_بي_يم_فوي_ضبط_يفس_سيتينجس": "pyemvue.pyemvue.PyEmVue.set_evse_settings",
    "بيمفوي_بيمفوي_بي_يم_فوي_ضبط_يكسيس_جينيراتيون": "pyemvue.pyemvue.PyEmVue.set_excess_generation",
    "بيمفوي_بيمفوي_بي_يم_فوي_لوجين": "pyemvue.pyemvue.PyEmVue.login",
    "بيمفوي_بيمفوي_بي_يم_فوي_لوجين_سيمولاتور": "pyemvue.pyemvue.PyEmVue.login_simulator",
    "بيمفوي_تدفق_ديفيك_ستاتوس_فرق": "pyemvue.stream.DeviceStatusDelta",
    "بيمفوي_تدفق_ديفيك_ستاتوس_فرق_جلب": "pyemvue.stream.DeviceStatusDelta.get",
    "بيمفوي_تدفق_ديفيك_ستاتوس_فرق_فروم_جسون_ديكتيوناري": "pyemvue.stream.DeviceStatusDelta.from_json_dictionary",
    "بيمفوي_تدفق_يمبوريا_تدفق_كلينت": "pyemvue.stream.EmporiaStreamClient",
    "بيمفوي_تدفق_يمبوريا_تدفق_كلينت_أضف_ليستينير": "pyemvue.stream.EmporiaStreamClient.add_listener",
    "بيمفوي_تدفق_يمبوريا_تدفق_كلينت_أغلق": "pyemvue.stream.EmporiaStreamClient.close",
    "بيمفوي_تدفق_يمبوريا_تدفق_كلينت_بارس_س_أسطر": "pyemvue.stream.EmporiaStreamClient.parse_sse_lines",
    "بيمفوي_تدفق_يمبوريا_تدفق_كلينت_شغّل": "pyemvue.stream.EmporiaStreamClient.run",
    "بيمفوي_تدفق_يمبوريا_تدفق_كلينت_ليستين": "pyemvue.stream.EmporiaStreamClient.listen",
    "بيمفوي_ديفيك_EVSE_ديفيك": "pyemvue.device.EVSEDevice",
    "بيمفوي_ديفيك_EVSE_ديفيك_اس_ديكتيوناري": "pyemvue.device.EVSEDevice.as_dictionary",
    "بيمفوي_ديفيك_EVSE_ديفيك_فروم_جسون_ديكتيوناري": "pyemvue.device.EVSEDevice.from_json_dictionary",
    "بيمفوي_ديفيك_اوتليت_ديفيك": "pyemvue.device.OutletDevice",
    "بيمفوي_ديفيك_اوتليت_ديفيك_اس_ديكتيوناري": "pyemvue.device.OutletDevice.as_dictionary",
    "بيمفوي_ديفيك_اوتليت_ديفيك_فروم_جسون_ديكتيوناري": "pyemvue.device.OutletDevice.from_json_dictionary",
    "بيمفوي_ديفيك_بيك_ديماند_حمّل": "pyemvue.device.PeakDemandLoad",
    "بيمفوي_ديفيك_بيك_ديماند_حمّل_اس_ديكتيوناري": "pyemvue.device.PeakDemandLoad.as_dictionary",
    "بيمفوي_ديفيك_بيك_ديماند_حمّل_فروم_جسون_ديكتيوناري": "pyemvue.device.PeakDemandLoad.from_json_dictionary",
    "بيمفوي_ديفيك_تشانيل": "pyemvue.device.Channel",
    "بيمفوي_ديفيك_تشانيل_ديفيك": "pyemvue.device.ChannelDevice",
    "بيمفوي_ديفيك_تشانيل_ديفيك_فروم_جسون_ديكتيوناري": "pyemvue.device.ChannelDevice.from_json_dictionary",
    "بيمفوي_ديفيك_تشانيل_فروم_جسون_ديكتيوناري": "pyemvue.device.Channel.from_json_dictionary",
    "بيمفوي_ديفيك_تشانيل_نوع": "pyemvue.device.ChannelType",
    "بيمفوي_ديفيك_تشانيل_نوع_فروم_جسون_ديكتيوناري": "pyemvue.device.ChannelType.from_json_dictionary",
    "بيمفوي_ديفيك_فوي_ديفيك": "pyemvue.device.VueDevice",
    "بيمفوي_ديفيك_فوي_ديفيك_بوبولات_لوكاتيون_بروبيرتيس_فروم_جسون": "pyemvue.device.VueDevice.populate_location_properties_from_json",
    "بيمفوي_ديفيك_فوي_ديفيك_تشانيل": "pyemvue.device.VueDeviceChannel",
    "بيمفوي_ديفيك_فوي_ديفيك_تشانيل_اس_ديكتيوناري": "pyemvue.device.VueDeviceChannel.as_dictionary",
    "بيمفوي_ديفيك_فوي_ديفيك_تشانيل_فروم_جسون_ديكتيوناري": "pyemvue.device.VueDeviceChannel.from_json_dictionary",
    "بيمفوي_ديفيك_فوي_ديفيك_تشانيل_وساج": "pyemvue.device.VueDeviceChannelUsage",
    "بيمفوي_ديفيك_فوي_ديفيك_تشانيل_وساج_اس_ديكتيوناري": "pyemvue.device.VueDeviceChannelUsage.as_dictionary",
    "بيمفوي_ديفيك_فوي_ديفيك_تشانيل_وساج_فروم_جسون_ديكتيوناري": "pyemvue.device.VueDeviceChannelUsage.from_json_dictionary",
    "بيمفوي_ديفيك_فوي_ديفيك_فروم_جسون_ديكتيوناري": "pyemvue.device.VueDevice.from_json_dictionary",
    "بيمفوي_ديفيك_فوي_سيت": "pyemvue.device.VueSite",
    "بيمفوي_ديفيك_فوي_سيت_اس_ديكتيوناري": "pyemvue.device.VueSite.as_dictionary",
    "بيمفوي_ديفيك_فوي_سيت_فروم_جسون_ديكتيوناري": "pyemvue.device.VueSite.from_json_dictionary",
    "بيمفوي_ديفيك_فوي_وساج_ديفيك": "pyemvue.device.VueUsageDevice",
    "بيمفوي_ديفيك_فوي_وساج_ديفيك_فروم_جسون_ديكتيوناري": "pyemvue.device.VueUsageDevice.from_json_dictionary",
    "بيمفوي_ديفيك_فيهيكل": "pyemvue.device.Vehicle",
    "بيمفوي_ديفيك_فيهيكل_اس_ديكتيوناري": "pyemvue.device.Vehicle.as_dictionary",
    "بيمفوي_ديفيك_فيهيكل_ستاتوس": "pyemvue.device.VehicleStatus",
    "بيمفوي_ديفيك_فيهيكل_ستاتوس_اس_ديكتيوناري": "pyemvue.device.VehicleStatus.as_dictionary",
    "بيمفوي_ديفيك_فيهيكل_ستاتوس_فروم_جسون_ديكتيوناري": "pyemvue.device.VehicleStatus.from_json_dictionary",
    "بيمفوي_ديفيك_فيهيكل_فروم_جسون_ديكتيوناري": "pyemvue.device.Vehicle.from_json_dictionary",
    "بيمفوي_ديفيك_مونثلي_بيك_ديماند": "pyemvue.device.MonthlyPeakDemand",
    "بيمفوي_ديفيك_مونثلي_بيك_ديماند_اس_ديكتيوناري": "pyemvue.device.MonthlyPeakDemand.as_dictionary",
    "بيمفوي_ديفيك_مونثلي_بيك_ديماند_فروم_جسون_ديكتيوناري": "pyemvue.device.MonthlyPeakDemand.from_json_dictionary",
    "بيمفوي_ديفيك_يفس_ستاتوس": "pyemvue.device.EvseStatus",
    "بيمفوي_ديفيك_يفس_ستاتوس_اس_ديكتيوناري": "pyemvue.device.EvseStatus.as_dictionary",
    "بيمفوي_ديفيك_يفس_ستاتوس_فروم_جسون_ديكتيوناري": "pyemvue.device.EvseStatus.from_json_dictionary",
    "بيمفوي_ديفيك_يفس_كونترول_ستاتوس": "pyemvue.device.EvseControlStatus",
    "بيمفوي_ديفيك_يفس_كونترول_ستاتوس_اس_ديكتيوناري": "pyemvue.device.EvseControlStatus.as_dictionary",
    "بيمفوي_ديفيك_يفس_كونترول_ستاتوس_فروم_جسون_ديكتيوناري": "pyemvue.device.EvseControlStatus.from_json_dictionary",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_حمّل": "pyemvue.device.ExcessGenerationLoad",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_حمّل_اس_ديكتيوناري": "pyemvue.device.ExcessGenerationLoad.as_dictionary",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_حمّل_فروم_جسون_ديكتيوناري": "pyemvue.device.ExcessGenerationLoad.from_json_dictionary",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_مونيتور": "pyemvue.device.ExcessGenerationMonitor",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_مونيتور_اس_ديكتيوناري": "pyemvue.device.ExcessGenerationMonitor.as_dictionary",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_مونيتور_فروم_جسون_ديكتيوناري": "pyemvue.device.ExcessGenerationMonitor.from_json_dictionary",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_مونيتورس": "pyemvue.device.ExcessGenerationMonitors",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_مونيتورس_اس_ديكتيوناري": "pyemvue.device.ExcessGenerationMonitors.as_dictionary",
    "بيمفوي_ديفيك_يكسيس_جينيراتيون_مونيتورس_فروم_جسون_ديكتيوناري": "pyemvue.device.ExcessGenerationMonitors.from_json_dictionary",
    "بيمفوي_ديفيك_ينيرجي_مونيتور_بيك_ديماند": "pyemvue.device.EnergyMonitorPeakDemand",
    "بيمفوي_ديفيك_ينيرجي_مونيتور_بيك_ديماند_اس_ديكتيوناري": "pyemvue.device.EnergyMonitorPeakDemand.as_dictionary",
    "بيمفوي_ديفيك_ينيرجي_مونيتور_بيك_ديماند_فروم_جسون_ديكتيوناري": "pyemvue.device.EnergyMonitorPeakDemand.from_json_dictionary",
    "بيمفوي_ديفيك_ينيرجي_مونيتور_يكسيس_جينيراتيون": "pyemvue.device.EnergyMonitorExcessGeneration",
    "بيمفوي_ديفيك_ينيرجي_مونيتور_يكسيس_جينيراتيون_اس_ديكتيوناري": "pyemvue.device.EnergyMonitorExcessGeneration.as_dictionary",
    "بيمفوي_ديفيك_ينيرجي_مونيتور_يكسيس_جينيراتيون_فروم_جسون_ديكتيوناري": "pyemvue.device.EnergyMonitorExcessGeneration.from_json_dictionary",
    "بيمفوي_كوستومير_كوستومير": "pyemvue.customer.Customer",
    "بيمفوي_كوستومير_كوستومير_فروم_جسون_ديكتيوناري": "pyemvue.customer.Customer.from_json_dictionary",
    "بيمفوي_ينومس_سكال": "pyemvue.enums.Scale",
    "بيمفوي_ينومس_ونيت": "pyemvue.enums.Unit",
}

PYEMVUE_CONSTS = {
    "بيمفوي_اوث_USER_POOL": "pyemvue.auth.USER_POOL",
    "بيمفوي_اوث_USER_POOL_URL": "pyemvue.auth.USER_POOL_URL",
    "بيمفوي_اوث_كلينت_ID": "pyemvue.auth.CLIENT_ID",
    "بيمفوي_بيمفوي_API_CHART_USAGE": "pyemvue.pyemvue.API_CHART_USAGE",
    "بيمفوي_بيمفوي_API_EVSE_سيتينجس": "pyemvue.pyemvue.API_EVSE_SETTINGS",
    "بيمفوي_بيمفوي_API_EVSE_كونترول": "pyemvue.pyemvue.API_EVSE_CONTROL",
    "بيمفوي_بيمفوي_API_GET_EVSES": "pyemvue.pyemvue.API_GET_EVSES",
    "بيمفوي_بيمفوي_API_GET_ستاتوس": "pyemvue.pyemvue.API_GET_STATUS",
    "بيمفوي_بيمفوي_API_PEAK_ديماند": "pyemvue.pyemvue.API_PEAK_DEMAND",
    "بيمفوي_بيمفوي_API_ROOT": "pyemvue.pyemvue.API_ROOT",
    "بيمفوي_بيمفوي_API_ROOT_V1": "pyemvue.pyemvue.API_ROOT_V1",
    "بيمفوي_بيمفوي_API_SITES_V1": "pyemvue.pyemvue.API_SITES_V1",
    "بيمفوي_بيمفوي_API_اوتليت": "pyemvue.pyemvue.API_OUTLET",
    "بيمفوي_بيمفوي_API_تشارجير": "pyemvue.pyemvue.API_CHARGER",
    "بيمفوي_بيمفوي_API_تشانيل_TYPES": "pyemvue.pyemvue.API_CHANNEL_TYPES",
    "بيمفوي_بيمفوي_API_تشانيلس": "pyemvue.pyemvue.API_CHANNELS",
    "بيمفوي_بيمفوي_API_تشانيلس_V1": "pyemvue.pyemvue.API_CHANNELS_V1",
    "بيمفوي_بيمفوي_API_ديفيسيس_USAGE": "pyemvue.pyemvue.API_DEVICES_USAGE",
    "بيمفوي_بيمفوي_API_ديفيسيس_USAGE_V1": "pyemvue.pyemvue.API_DEVICES_USAGE_V1",
    "بيمفوي_بيمفوي_API_ديفيسيس_V1": "pyemvue.pyemvue.API_DEVICES_V1",
    "بيمفوي_بيمفوي_API_ديفيك_بروبيرتيس": "pyemvue.pyemvue.API_DEVICE_PROPERTIES",
    "بيمفوي_بيمفوي_API_فيهيكل_ستاتوس": "pyemvue.pyemvue.API_VEHICLE_STATUS",
    "بيمفوي_بيمفوي_API_فيهيكليس": "pyemvue.pyemvue.API_VEHICLES",
    "بيمفوي_بيمفوي_API_كورينت_MONTH_PEAK_ديماند": "pyemvue.pyemvue.API_CURRENT_MONTH_PEAK_DEMAND",
    "بيمفوي_بيمفوي_API_كوستومير": "pyemvue.pyemvue.API_CUSTOMER",
    "بيمفوي_بيمفوي_API_كوستومير_ديفيسيس": "pyemvue.pyemvue.API_CUSTOMER_DEVICES",
    "بيمفوي_بيمفوي_API_مينتينانك": "pyemvue.pyemvue.API_MAINTENANCE",
    "بيمفوي_بيمفوي_API_يكسيس_جينيراتيون": "pyemvue.pyemvue.API_EXCESS_GENERATION",
    "بيمفوي_بيمفوي_API_ينيرجي_مونيتور_PEAK_ديماند": "pyemvue.pyemvue.API_ENERGY_MONITOR_PEAK_DEMAND",
    "بيمفوي_بيمفوي_API_ينيرجي_مونيتور_يكسيس_جينيراتيون": "pyemvue.pyemvue.API_ENERGY_MONITOR_EXCESS_GENERATION",
    "بيمفوي_تدفق_افتراضي_EVENT_TYPES": "pyemvue.stream.DEFAULT_EVENT_TYPES",
    "بيمفوي_تدفق_افتراضي_تدفق_URL": "pyemvue.stream.DEFAULT_STREAM_URL",
}

IMPORT_MODULES = ['pyemvue', 'pyemvue.auth', 'pyemvue.customer', 'pyemvue.device', 'pyemvue.enums', 'pyemvue.pyemvue', 'pyemvue.stream']
IMPORT_CHECK = r"(?<![\w.])(?:pyemvue)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEMVUE_HELP = [
    "# pyemvue - مكتبة pyemvue للغة APL",
]

_PYEMVUE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyemvue_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEMVUE_CONSTS:
        return PYEMVUE_CONSTS[word]
    if word in PYEMVUE_FUNCS:
        return PYEMVUE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEMVUE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEMVUE_TOKEN.sub(_pyemvue_replace, text)
