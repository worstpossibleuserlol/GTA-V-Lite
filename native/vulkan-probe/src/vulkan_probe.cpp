#include <jni.h>
#include <vulkan/vulkan.h>

#include <sstream>
#include <string>
#include <unistd.h>
#include <vector>

namespace {

std::string json_escape(const std::string& value) {
    std::ostringstream out;
    for (unsigned char ch : value) {
        switch (ch) {
            case '"': out << "\\\""; break;
            case '\\': out << "\\\\"; break;
            case '\b': out << "\\b"; break;
            case '\f': out << "\\f"; break;
            case '\n': out << "\\n"; break;
            case '\r': out << "\\r"; break;
            case '\t': out << "\\t"; break;
            default:
                if (ch < 0x20) {
                    static const char* hex = "0123456789abcdef";
                    out << "\\u00" << hex[(ch >> 4) & 0xf] << hex[ch & 0xf];
                } else {
                    out << static_cast<char>(ch);
                }
        }
    }
    return out.str();
}

const char* device_type_name(VkPhysicalDeviceType type) {
    switch (type) {
        case VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU: return "integrated_gpu";
        case VK_PHYSICAL_DEVICE_TYPE_DISCRETE_GPU: return "discrete_gpu";
        case VK_PHYSICAL_DEVICE_TYPE_VIRTUAL_GPU: return "virtual_gpu";
        case VK_PHYSICAL_DEVICE_TYPE_CPU: return "cpu";
        default: return "other";
    }
}

struct FormatSpec {
    VkFormat format;
    const char* name;
};

std::string collect_report() {
    std::ostringstream out;
    const long page_size_bytes = sysconf(_SC_PAGESIZE);
    const std::string page_size_json =
        page_size_bytes > 0 ? std::to_string(page_size_bytes) : "null";
    VkApplicationInfo app_info{};
    app_info.sType = VK_STRUCTURE_TYPE_APPLICATION_INFO;
    app_info.pApplicationName = "GTA V Lite Compatibility Probe";
    app_info.applicationVersion = VK_MAKE_VERSION(0, 1, 0);
    app_info.pEngineName = "GTA V Lite Probe";
    app_info.engineVersion = VK_MAKE_VERSION(0, 1, 0);
    app_info.apiVersion = VK_API_VERSION_1_0;

    VkInstanceCreateInfo create_info{};
    create_info.sType = VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO;
    create_info.pApplicationInfo = &app_info;

    VkInstance instance = VK_NULL_HANDLE;
    const VkResult create_result = vkCreateInstance(&create_info, nullptr, &instance);
    if (create_result != VK_SUCCESS) {
        out << "{\"schema_version\":1,\"system_page_size_bytes\":" << page_size_json << ",\"status\":\"failed\",\"stage\":\"vkCreateInstance\","
            << "\"vk_result\":" << static_cast<int>(create_result)
            << ",\"note\":\"Vulkan instance creation failed; this does not identify the root cause.\"}";
        return out.str();
    }

    uint32_t device_count = 0;
    VkResult result = vkEnumeratePhysicalDevices(instance, &device_count, nullptr);
    if (result != VK_SUCCESS || device_count == 0) {
        vkDestroyInstance(instance, nullptr);
        out << "{\"schema_version\":1,\"system_page_size_bytes\":" << page_size_json << ",\"status\":\"failed\",\"stage\":\"vkEnumeratePhysicalDevices\","
            << "\"vk_result\":" << static_cast<int>(result) << ",\"physical_device_count\":" << device_count << "}";
        return out.str();
    }

    std::vector<VkPhysicalDevice> devices(device_count);
    result = vkEnumeratePhysicalDevices(instance, &device_count, devices.data());
    if (result != VK_SUCCESS) {
        vkDestroyInstance(instance, nullptr);
        out << "{\"schema_version\":1,\"system_page_size_bytes\":" << page_size_json << ",\"status\":\"failed\",\"stage\":\"read_physical_devices\","
            << "\"vk_result\":" << static_cast<int>(result) << "}";
        return out.str();
    }

    const FormatSpec formats[] = {
        {VK_FORMAT_R8G8B8A8_UNORM, "rgba8_unorm"},
        {VK_FORMAT_B8G8R8A8_UNORM, "bgra8_unorm"},
        {VK_FORMAT_R8G8B8A8_SRGB, "rgba8_srgb"},
        {VK_FORMAT_R16G16B16A16_SFLOAT, "rgba16_sfloat"},
        {VK_FORMAT_ETC2_R8G8B8_UNORM_BLOCK, "etc2_rgb8"},
        {VK_FORMAT_ASTC_4x4_UNORM_BLOCK, "astc_4x4"}
    };

    out << "{\"schema_version\":1,\"system_page_size_bytes\":" << page_size_json << ",\"status\":\"enumerated\",\"physical_device_count\":" << device_count
        << ",\"devices\":[";
    for (uint32_t index = 0; index < device_count; ++index) {
        if (index) out << ",";
        const VkPhysicalDevice device = devices[index];
        VkPhysicalDeviceProperties properties{};
        VkPhysicalDeviceFeatures features{};
        VkPhysicalDeviceMemoryProperties memory{};
        vkGetPhysicalDeviceProperties(device, &properties);
        vkGetPhysicalDeviceFeatures(device, &features);
        vkGetPhysicalDeviceMemoryProperties(device, &memory);

        uint32_t extension_count = 0;
        VkResult ext_result = vkEnumerateDeviceExtensionProperties(device, nullptr, &extension_count, nullptr);
        std::vector<VkExtensionProperties> extensions;
        if (ext_result == VK_SUCCESS && extension_count > 0) {
            extensions.resize(extension_count);
            ext_result = vkEnumerateDeviceExtensionProperties(device, nullptr, &extension_count, extensions.data());
        }

        uint32_t queue_count = 0;
        vkGetPhysicalDeviceQueueFamilyProperties(device, &queue_count, nullptr);
        std::vector<VkQueueFamilyProperties> queues(queue_count);
        if (queue_count > 0) vkGetPhysicalDeviceQueueFamilyProperties(device, &queue_count, queues.data());

        out << "{\"index\":" << index
            << ",\"name\":\"" << json_escape(properties.deviceName) << "\""
            << ",\"vendor_id\":" << properties.vendorID
            << ",\"device_id\":" << properties.deviceID
            << ",\"device_type\":\"" << device_type_name(properties.deviceType) << "\""
            << ",\"api_version\":{\"major\":" << VK_VERSION_MAJOR(properties.apiVersion)
            << ",\"minor\":" << VK_VERSION_MINOR(properties.apiVersion)
            << ",\"patch\":" << VK_VERSION_PATCH(properties.apiVersion) << "}"
            << ",\"driver_version_raw\":" << properties.driverVersion
            << ",\"limits\":{\"max_image_dimension_2d\":" << properties.limits.maxImageDimension2D
            << ",\"max_bound_descriptor_sets\":" << properties.limits.maxBoundDescriptorSets
            << ",\"max_push_constants_size\":" << properties.limits.maxPushConstantsSize
            << "},\"features\":{\"sampler_anisotropy\":" << (features.samplerAnisotropy ? "true" : "false")
            << ",\"texture_compression_etc2\":" << (features.textureCompressionETC2 ? "true" : "false")
            << ",\"texture_compression_astc_ldr\":" << (features.textureCompressionASTC_LDR ? "true" : "false")
            << ",\"texture_compression_bc\":" << (features.textureCompressionBC ? "true" : "false")
            << ",\"geometry_shader\":" << (features.geometryShader ? "true" : "false")
            << "},\"memory_heaps\":[";
        for (uint32_t heap = 0; heap < memory.memoryHeapCount; ++heap) {
            if (heap) out << ",";
            out << "{\"size_bytes\":" << memory.memoryHeaps[heap].size
                << ",\"device_local\":"
                << ((memory.memoryHeaps[heap].flags & VK_MEMORY_HEAP_DEVICE_LOCAL_BIT) ? "true" : "false") << "}";
        }
        out << "],\"memory_types\":[";
        for (uint32_t type = 0; type < memory.memoryTypeCount; ++type) {
            if (type) out << ",";
            out << "{\"heap_index\":" << memory.memoryTypes[type].heapIndex
                << ",\"property_flags\":" << memory.memoryTypes[type].propertyFlags << "}";
        }
        out << "],\"queue_families\":[";
        for (uint32_t queue = 0; queue < queue_count; ++queue) {
            if (queue) out << ",";
            out << "{\"queue_count\":" << queues[queue].queueCount
                << ",\"graphics\":" << ((queues[queue].queueFlags & VK_QUEUE_GRAPHICS_BIT) ? "true" : "false")
                << ",\"compute\":" << ((queues[queue].queueFlags & VK_QUEUE_COMPUTE_BIT) ? "true" : "false")
                << ",\"transfer\":" << ((queues[queue].queueFlags & VK_QUEUE_TRANSFER_BIT) ? "true" : "false") << "}";
        }
        out << "],\"format_features\":[";
        for (size_t format_index = 0; format_index < sizeof(formats) / sizeof(formats[0]); ++format_index) {
            if (format_index) out << ",";
            VkFormatProperties format_properties{};
            vkGetPhysicalDeviceFormatProperties(device, formats[format_index].format, &format_properties);
            out << "{\"name\":\"" << formats[format_index].name
                << "\",\"linear_tiling_flags\":" << format_properties.linearTilingFeatures
                << ",\"optimal_tiling_flags\":" << format_properties.optimalTilingFeatures
                << ",\"buffer_flags\":" << format_properties.bufferFeatures << "}";
        }
        out << "],\"extensions_status\":\"" << (ext_result == VK_SUCCESS ? "enumerated" : "failed")
            << "\",\"device_extensions\":[";
        if (ext_result == VK_SUCCESS) {
            for (uint32_t ext = 0; ext < extension_count; ++ext) {
                if (ext) out << ",";
                out << "\"" << json_escape(extensions[ext].extensionName) << "\"";
            }
        }
        out << "]}";
    }
    out << "],\"limitations\":["
        << "\"Enumerates device properties only; it does not create an Android rendering surface.\","
        << "\"It does not compile shaders, run a renderer, load game data, or test gameplay.\","
        << "\"Heap sizes are reported physical properties, not current free-memory budgets.\","
        << "\"Vulkan enumeration does not certify compatibility with a game runtime.\"]}";
    vkDestroyInstance(instance, nullptr);
    return out.str();
}

}  // namespace

extern "C" JNIEXPORT jstring JNICALL
Java_com_worstpossibleuserlol_gtavlite_compat_VulkanProbe_nativeCollect(JNIEnv* env, jclass) {
    const std::string report = collect_report();
    return env->NewStringUTF(report.c_str());
}
