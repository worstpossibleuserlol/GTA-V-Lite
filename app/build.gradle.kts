plugins {
    id("com.android.application")
}

android {
    namespace = "com.worstpossibleuserlol.gtavlite"
    compileSdk = 36

    ndkVersion = "30.0.16248370"

    defaultConfig {
        applicationId = "com.worstpossibleuserlol.gtavlite"
        minSdk = 26
        targetSdk = 36
        versionCode = 1
        versionName = "0.1.0-dev"
        ndk {
            abiFilters += listOf("arm64-v8a")
        }
    }

    externalNativeBuild {
        cmake {
            path = file("src/main/cpp/CMakeLists.txt")
            version = "3.22.1"
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    // AGP 9.5 provides built-in Kotlin support. Its Kotlin JVM target follows
    // compileOptions.targetCompatibility, so no separate Kotlin plugin is used.

    buildTypes {
        debug {
            applicationIdSuffix = ".debug"
            versionNameSuffix = "-debug"
        }
        release {
            isMinifyEnabled = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
}

dependencies {
    // Compatibility-first shell intentionally starts with Android platform APIs only.
}
