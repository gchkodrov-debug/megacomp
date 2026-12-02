# ATLAS_Grand_Library_SPZ_Cameras_Only.zip — verbatim key-text transcription (partner outbox watch, 2026-12-01)
Drive file id: 1Mobh2NrmFdfplnV8LOyy_5GkiktIeZG_ · created 2026-12-02T04:38:24.175Z (2026-12-01 22:38:24 CT) · size 32308347 B · sha256 3a0dc47fd26ab432183925cc1f2985398a39a9661d0af4ef7a17b49e464eed34 · 3 members: splats/01-splats-1.spz (32288880 B, sha256 d0ad5915651e1c8cd892bc292e26cae9131f433cd20d04f9c996436f28ffd466 — exactly matching the expected hash/size declared in PROVADIA_GRAND_LIBRARY_SAMPLE_v0_3_0's ASSET_MANIFEST.json), cameras.json (21134 B, 20 camera entries), scene.json (25681 B, 20 frames, sceneId wsess_2798ac3933904f75838b53f527153935). This is the SPZ+cameras-only re-attachment the v0.3.0 DELIVERY_MANIFEST requested (the full viewfinder ZIP exceeded the 45 MiB chat-to-VM sync ceiling). The .spz is binary Gaussian-splat data — hash-recorded here, not transcribed; cameras.json and scene.json follow verbatim.

---
## cameras.json (verbatim)

```json
[
  {
    "imageAsset": {
      "assetId": "asset_62e0e15e93ba4234a1af99e9dc8694a5",
      "url": "01-founder-plate3-grand-library-hall-4k-2026-11-27.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 741.4857177734375,
        "fy": 741.4857177734375,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          4.440892098500626e-16,
          7.058104515075684,
          0
        ],
        "quaternion": [
          -0.0630543663449872,
          0.3155121655875405,
          0.020711251767059024,
          0.9465977309825617
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_1ab920a337a908f969a9a97341467d13",
        "url": "01-founder-plate3-grand-library-hall-4k-2026-11-27-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_1d4fe868ff9be23ac0dfb7eeef71b927",
        "url": "01-founder-plate3-grand-library-hall-4k-2026-11-27-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_7bacf6259eabaadb0661c04999486d71",
      "url": "02-view.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 741.4857177734375,
        "fy": 741.4857177734375,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          3,
          2.5,
          4
        ],
        "quaternion": [
          -0.15894571285596912,
          0.31175778710130225,
          0.05298190428532305,
          0.9352733613039068
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_77aa7aaadad6514cb5d2fffccd591ecd",
        "url": "02-view-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_8106cdcc097feca1dc401a5803bf0f71",
        "url": "02-view-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_37e09f649cd2423480a8a6d37488e223",
      "url": "03-founder-plate-grand-library-2026-11-27.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 1024.5279541015625,
        "fy": 1024.5279541015625,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          1.2469744682312012,
          0.025741458587392962
        ],
        "quaternion": [
          0.06292575873387339,
          0.31967540392844523,
          -0.02335653006486092,
          0.9451467915166835
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_eccda8a443c1f57ba6dd461152ecd38b",
        "url": "03-founder-plate-grand-library-2026-11-27-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_45da3c2c5eb7c7c0d5844591d1a48806",
        "url": "03-founder-plate-grand-library-2026-11-27-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_abeb7e36dbe84dd5914556e1e4a04097",
      "url": "04-founder-plate3-scrolls-library-4k-2026-11-27.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 763.2715454101562,
        "fy": 763.2715454101562,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          2.108978509902954,
          0.025741458587392962
        ],
        "quaternion": [
          0.11487639110751106,
          0.3183071655036013,
          -0.04292085155383349,
          0.9400222144487177
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_27a061c277ec1320ab7e489db82e803d",
        "url": "04-founder-plate3-scrolls-library-4k-2026-11-27-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_011160aa5d8d95b2ad63b42d88f2b123",
        "url": "04-founder-plate3-scrolls-library-4k-2026-11-27-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_ce6d20c9a75c4b8797742b09a93ba82e",
      "url": "05-founder-plate3-solnik-library-entrance-4k-2026-11-27.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 962.977783203125,
        "fy": 962.977783203125,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          0.6134907007217407,
          0.025741458587392962
        ],
        "quaternion": [
          0.0870743332790774,
          0.3188777234230914,
          -0.028913173718864038,
          0.943344627574681
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_c9286b61eae09ba92c34422dd42640e5",
        "url": "05-founder-plate3-solnik-library-entrance-4k-2026-11-27-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_26d4c96237e672176de0397c71f45263",
        "url": "05-founder-plate3-solnik-library-entrance-4k-2026-11-27-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_521be642506d4b6191b7fbc9caa59c8a",
      "url": "06-founder-plate3-solnik-library-of-living-scrolls-4k-2026-11-27.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 962.5460815429688,
        "fy": 962.5460815429688,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          1.6156409978866577,
          0.025741458587392962
        ],
        "quaternion": [
          0.028188609656498217,
          0.32019215953930924,
          -0.012113886648743095,
          0.94685565795714
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_479220e7085c3b83d99ef565cfd3cb17",
        "url": "06-founder-plate3-solnik-library-of-living-scrolls-4k-2026-11-27-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_55abc862634a51eba38aeb92657cda34",
        "url": "06-founder-plate3-solnik-library-of-living-scrolls-4k-2026-11-27-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_bd1688baeacd4f3e893310a2c4f48080",
      "url": "07-founder-plate4-grand-library-4k-second-angle-4k-2026-11-28.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 564.422119140625,
        "fy": 564.422119140625,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          5.816587924957275,
          0.025741458587392962
        ],
        "quaternion": [
          -0.02704061184734746,
          0.3201084111492087,
          0.007672539100619541,
          0.9469638549417818
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_1292b1abdd9149466e43740ce3de820d",
        "url": "07-founder-plate4-grand-library-4k-second-angle-4k-2026-11-28-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_19ea1ab88b64869ad8f54440cf216da6",
        "url": "07-founder-plate4-grand-library-4k-second-angle-4k-2026-11-28-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_f89c8ad6f859493389977a0a3aa55fcf",
      "url": "08-founder-plate4-grand-library-dome-4k-2026-11-28.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 663.5833129882812,
        "fy": 663.5833129882812,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          -0.7697922587394714,
          0.025741458587392962
        ],
        "quaternion": [
          0.254383151699693,
          0.3080471780001807,
          -0.08391472931783416,
          0.9128825041926102
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_18e1fedcb4eb529d2021a3261bd934df",
        "url": "08-founder-plate4-grand-library-dome-4k-2026-11-28-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_b906cdcf74ee7d3da8d0b96ecb19b1b8",
        "url": "08-founder-plate4-grand-library-dome-4k-2026-11-28-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_80bdf7806b3149c5af918a5be27300b8",
      "url": "09-founder-plate4-grand-library-reading-hall-night-4k-2026-11-28.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 661.7525634765625,
        "fy": 661.7525634765625,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          1.6746423244476318,
          0.025741458587392962
        ],
        "quaternion": [
          0.011886033509470026,
          0.32026223861328007,
          -0.005539160234515104,
          0.9472381635205154
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_1e9760edfec88688c394f226ad089ced",
        "url": "09-founder-plate4-grand-library-reading-hall-night-4k-2026-11-28-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_495474e3b89abc4364d7395081050e36",
        "url": "09-founder-plate4-grand-library-reading-hall-night-4k-2026-11-28-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_b144f6049e74449faf728bcc34f1cef9",
      "url": "10-founder-plate4-librarians-desk-of-light-4k-2026-11-28.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 760.0665893554688,
        "fy": 760.0665893554688,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          0.8885319232940674,
          0.025741458587392962
        ],
        "quaternion": [
          -0.008067052215669534,
          0.32024774843377113,
          0.0007914929051423975,
          0.9472991480153622
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_88d39a8b480b3d75e8bd2ab4d9069128",
        "url": "10-founder-plate4-librarians-desk-of-light-4k-2026-11-28-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_668e383912fa6cad2c8884eddc5211b4",
        "url": "10-founder-plate4-librarians-desk-of-light-4k-2026-11-28-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_1a25badaa06f4a65a07c0fa9db16b240",
      "url": "11-founder-plate4-library-of-living-scrolls-4k-2026-11-28.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 865.1965942382812,
        "fy": 865.1965942382812,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          0.9292972087860107,
          0.025741458587392962
        ],
        "quaternion": [
          0.11297863829831016,
          0.3180340862193606,
          -0.03869703349317964,
          0.9405278767212079
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_5f125f66bd096f071debd8996f8fcef8",
        "url": "11-founder-plate4-library-of-living-scrolls-4k-2026-11-28-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_d8c76afc27eaed7547e67f63d62fd4c9",
        "url": "11-founder-plate4-library-of-living-scrolls-4k-2026-11-28-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_dc8723b40eb64ccb84909551ae84b8a7",
      "url": "12-library-extra-01-hall-with-light.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 742.90234375,
        "fy": 742.90234375,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          7.093416690826416,
          0.025741458587392962
        ],
        "quaternion": [
          -0.06243753420025188,
          0.319551863657644,
          0.020656394493195625,
          0.9452838061251555
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_e2296d87200b90a0e2fada5e11c9031c",
        "url": "12-library-extra-01-hall-with-light-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_403f5ee21a3f491f73c9362f8b8297c9",
        "url": "12-library-extra-01-hall-with-light-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_30b785a4289e4cf99c99dd093f94e2ac",
      "url": "13-library-extra-02-great-hall-view.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 564.422119140625,
        "fy": 564.422119140625,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          5.817136287689209,
          0.025741458587392962
        ],
        "quaternion": [
          -0.027036019889408652,
          0.3201084614553416,
          0.00767100061417534,
          0.9469639815129247
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_88b307d6f1d0bd3401d2cec8d8b61d3a",
        "url": "13-library-extra-02-great-hall-view-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_8e9a67adefc93a25e785e2b802f02fef",
        "url": "13-library-extra-02-great-hall-view-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_57d4340f16a94c6a81ff8b0c6d9e0de3",
      "url": "14-library-extra-03-scrolls-hall-shelves.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 763.2715454101562,
        "fy": 763.2715454101562,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          2.1093828678131104,
          0.025741458587392962
        ],
        "quaternion": [
          0.11489377967110863,
          0.3183065659130158,
          -0.04292731799169395,
          0.9400199970530361
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_6d3fa3631adc3e16e71c5cededd17da9",
        "url": "14-library-extra-03-scrolls-hall-shelves-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_7ad897f31c80d2c57cba96c7f01c9428",
        "url": "14-library-extra-03-scrolls-hall-shelves-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_58e5aee270624913a960f3c8144de5c0",
      "url": "15-library-extra-04-reading-hall-lanterns.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 661.7525634765625,
        "fy": 661.7525634765625,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          1.6746423244476318,
          0.025741458587392962
        ],
        "quaternion": [
          0.011886033509470026,
          0.32026223861328007,
          -0.005539160234515104,
          0.9472381635205154
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_30100778b7ee23134c87ec494baca591",
        "url": "15-library-extra-04-reading-hall-lanterns-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_675106e62ee29a4ff38169cbfa89bb9a",
        "url": "15-library-extra-04-reading-hall-lanterns-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_9016c01985f94bcdb8b113f169e3564a",
      "url": "16-library-extra-05-dome-golden-constellation.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 663.5833129882812,
        "fy": 663.5833129882812,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          -0.7697922587394714,
          0.025741458587392962
        ],
        "quaternion": [
          0.254383151699693,
          0.3080471780001807,
          -0.08391472931783416,
          0.9128825041926102
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_5189561543041bb218991a56626785e4",
        "url": "16-library-extra-05-dome-golden-constellation-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_730094f779990f76bac18b6dd0de18c3",
        "url": "16-library-extra-05-dome-golden-constellation-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_0184daafaf544878807e7d25ec1fee05",
      "url": "17-library-extra-06-scroll-unfurling.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 865.1965942382812,
        "fy": 865.1965942382812,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          0.9292972087860107,
          0.025741458587392962
        ],
        "quaternion": [
          0.11297863829831016,
          0.3180340862193606,
          -0.03869703349317964,
          0.9405278767212079
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_9cdc3b3fee83bc0487cce181f45cc005",
        "url": "17-library-extra-06-scroll-unfurling-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_b6c523c2350d8c220bdf44d5a57fd6f2",
        "url": "17-library-extra-06-scroll-unfurling-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_63ab71aed70d45cc835bf5123c0f4588",
      "url": "18-library-extra-07-open-book.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 1021.1286010742188,
        "fy": 1021.1286010742188,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          1.1948953866958618,
          0.025741458587392962
        ],
        "quaternion": [
          0.008969104939210222,
          0.3202561798272114,
          -0.0028386206391367293,
          0.9472842639207818
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_90f03764f950209a20cad94dc4ae362f",
        "url": "18-library-extra-07-open-book-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_9acf3ed0f0a0efa865f7a2547e5ebf8a",
        "url": "18-library-extra-07-open-book-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_6b70f2b29e70403fa918a0d22b707eab",
      "url": "19-library-extra-08-golden-light.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 1024.5279541015625,
        "fy": 1024.5279541015625,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          -0.03401862980584536,
          1.2476290464401245,
          0.025741458587392962
        ],
        "quaternion": [
          0.06292553518955617,
          0.31967545313329165,
          -0.02335728824758629,
          0.9451467710206981
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_9f227d430902e2d384f6fa19701c7359",
        "url": "19-library-extra-08-golden-light-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_007ea1a25b941045f51d754f80b3c648",
        "url": "19-library-extra-08-golden-light-depth.exr"
      }
    }
  },
  {
    "imageAsset": {
      "assetId": "asset_7cc1a2d6f5aac1f3514071d18aa98a07",
      "url": "20-view.png"
    },
    "camera": {
      "intrinsics": {
        "fx": 768.4472884640348,
        "fy": 768.4472884640348,
        "cx": 640,
        "cy": 360,
        "width": 1280,
        "height": 720
      },
      "extrinsics": {
        "position": [
          3,
          2.5,
          4
        ],
        "quaternion": [
          -0.15543273374268138,
          0.3159316029799364,
          0.0525487211763253,
          0.9344873029755607
        ],
        "coordinateSystem": "rub"
      }
    },
    "depth": {
      "confidenceAsset": {
        "assetId": "asset_5a067e943030fd60ce9f424192746adc",
        "url": "20-view-confidence.png"
      },
      "depthAsset": {
        "assetId": "asset_fb62c1364f33868be25f9626f3b02414",
        "url": "20-view-depth.exr"
      }
    }
  }
]
```

---
## scene.json (verbatim)

```json
{
  "version": 1,
  "sceneId": "wsess_2798ac3933904f75838b53f527153935",
  "frames": [
    {
      "imageAsset": {
        "assetId": "asset_62e0e15e93ba4234a1af99e9dc8694a5",
        "url": "01-founder-plate3-grand-library-hall-4k-2026-11-27.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 741.4857177734375,
          "fy": 741.4857177734375,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            4.440892098500626e-16,
            7.058104515075684,
            0
          ],
          "quaternion": [
            -0.0630543663449872,
            0.3155121655875405,
            0.020711251767059024,
            0.9465977309825617
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_1ab920a337a908f969a9a97341467d13",
          "url": "01-founder-plate3-grand-library-hall-4k-2026-11-27-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_1d4fe868ff9be23ac0dfb7eeef71b927",
          "url": "01-founder-plate3-grand-library-hall-4k-2026-11-27-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_7bacf6259eabaadb0661c04999486d71",
        "url": "02-view.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 741.4857177734375,
          "fy": 741.4857177734375,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            3,
            2.5,
            4
          ],
          "quaternion": [
            -0.15894571285596912,
            0.31175778710130225,
            0.05298190428532305,
            0.9352733613039068
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_77aa7aaadad6514cb5d2fffccd591ecd",
          "url": "02-view-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_8106cdcc097feca1dc401a5803bf0f71",
          "url": "02-view-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_37e09f649cd2423480a8a6d37488e223",
        "url": "03-founder-plate-grand-library-2026-11-27.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 1024.5279541015625,
          "fy": 1024.5279541015625,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            1.2469744682312012,
            0.025741458587392962
          ],
          "quaternion": [
            0.06292575873387339,
            0.31967540392844523,
            -0.02335653006486092,
            0.9451467915166835
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_eccda8a443c1f57ba6dd461152ecd38b",
          "url": "03-founder-plate-grand-library-2026-11-27-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_45da3c2c5eb7c7c0d5844591d1a48806",
          "url": "03-founder-plate-grand-library-2026-11-27-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_abeb7e36dbe84dd5914556e1e4a04097",
        "url": "04-founder-plate3-scrolls-library-4k-2026-11-27.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 763.2715454101562,
          "fy": 763.2715454101562,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            2.108978509902954,
            0.025741458587392962
          ],
          "quaternion": [
            0.11487639110751106,
            0.3183071655036013,
            -0.04292085155383349,
            0.9400222144487177
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_27a061c277ec1320ab7e489db82e803d",
          "url": "04-founder-plate3-scrolls-library-4k-2026-11-27-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_011160aa5d8d95b2ad63b42d88f2b123",
          "url": "04-founder-plate3-scrolls-library-4k-2026-11-27-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_ce6d20c9a75c4b8797742b09a93ba82e",
        "url": "05-founder-plate3-solnik-library-entrance-4k-2026-11-27.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 962.977783203125,
          "fy": 962.977783203125,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            0.6134907007217407,
            0.025741458587392962
          ],
          "quaternion": [
            0.0870743332790774,
            0.3188777234230914,
            -0.028913173718864038,
            0.943344627574681
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_c9286b61eae09ba92c34422dd42640e5",
          "url": "05-founder-plate3-solnik-library-entrance-4k-2026-11-27-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_26d4c96237e672176de0397c71f45263",
          "url": "05-founder-plate3-solnik-library-entrance-4k-2026-11-27-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_521be642506d4b6191b7fbc9caa59c8a",
        "url": "06-founder-plate3-solnik-library-of-living-scrolls-4k-2026-11-27.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 962.5460815429688,
          "fy": 962.5460815429688,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            1.6156409978866577,
            0.025741458587392962
          ],
          "quaternion": [
            0.028188609656498217,
            0.32019215953930924,
            -0.012113886648743095,
            0.94685565795714
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_479220e7085c3b83d99ef565cfd3cb17",
          "url": "06-founder-plate3-solnik-library-of-living-scrolls-4k-2026-11-27-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_55abc862634a51eba38aeb92657cda34",
          "url": "06-founder-plate3-solnik-library-of-living-scrolls-4k-2026-11-27-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_bd1688baeacd4f3e893310a2c4f48080",
        "url": "07-founder-plate4-grand-library-4k-second-angle-4k-2026-11-28.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 564.422119140625,
          "fy": 564.422119140625,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            5.816587924957275,
            0.025741458587392962
          ],
          "quaternion": [
            -0.02704061184734746,
            0.3201084111492087,
            0.007672539100619541,
            0.9469638549417818
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_1292b1abdd9149466e43740ce3de820d",
          "url": "07-founder-plate4-grand-library-4k-second-angle-4k-2026-11-28-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_19ea1ab88b64869ad8f54440cf216da6",
          "url": "07-founder-plate4-grand-library-4k-second-angle-4k-2026-11-28-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_f89c8ad6f859493389977a0a3aa55fcf",
        "url": "08-founder-plate4-grand-library-dome-4k-2026-11-28.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 663.5833129882812,
          "fy": 663.5833129882812,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            -0.7697922587394714,
            0.025741458587392962
          ],
          "quaternion": [
            0.254383151699693,
            0.3080471780001807,
            -0.08391472931783416,
            0.9128825041926102
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_18e1fedcb4eb529d2021a3261bd934df",
          "url": "08-founder-plate4-grand-library-dome-4k-2026-11-28-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_b906cdcf74ee7d3da8d0b96ecb19b1b8",
          "url": "08-founder-plate4-grand-library-dome-4k-2026-11-28-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_80bdf7806b3149c5af918a5be27300b8",
        "url": "09-founder-plate4-grand-library-reading-hall-night-4k-2026-11-28.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 661.7525634765625,
          "fy": 661.7525634765625,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            1.6746423244476318,
            0.025741458587392962
          ],
          "quaternion": [
            0.011886033509470026,
            0.32026223861328007,
            -0.005539160234515104,
            0.9472381635205154
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_1e9760edfec88688c394f226ad089ced",
          "url": "09-founder-plate4-grand-library-reading-hall-night-4k-2026-11-28-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_495474e3b89abc4364d7395081050e36",
          "url": "09-founder-plate4-grand-library-reading-hall-night-4k-2026-11-28-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_b144f6049e74449faf728bcc34f1cef9",
        "url": "10-founder-plate4-librarians-desk-of-light-4k-2026-11-28.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 760.0665893554688,
          "fy": 760.0665893554688,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            0.8885319232940674,
            0.025741458587392962
          ],
          "quaternion": [
            -0.008067052215669534,
            0.32024774843377113,
            0.0007914929051423975,
            0.9472991480153622
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_88d39a8b480b3d75e8bd2ab4d9069128",
          "url": "10-founder-plate4-librarians-desk-of-light-4k-2026-11-28-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_668e383912fa6cad2c8884eddc5211b4",
          "url": "10-founder-plate4-librarians-desk-of-light-4k-2026-11-28-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_1a25badaa06f4a65a07c0fa9db16b240",
        "url": "11-founder-plate4-library-of-living-scrolls-4k-2026-11-28.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 865.1965942382812,
          "fy": 865.1965942382812,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            0.9292972087860107,
            0.025741458587392962
          ],
          "quaternion": [
            0.11297863829831016,
            0.3180340862193606,
            -0.03869703349317964,
            0.9405278767212079
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_5f125f66bd096f071debd8996f8fcef8",
          "url": "11-founder-plate4-library-of-living-scrolls-4k-2026-11-28-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_d8c76afc27eaed7547e67f63d62fd4c9",
          "url": "11-founder-plate4-library-of-living-scrolls-4k-2026-11-28-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_dc8723b40eb64ccb84909551ae84b8a7",
        "url": "12-library-extra-01-hall-with-light.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 742.90234375,
          "fy": 742.90234375,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            7.093416690826416,
            0.025741458587392962
          ],
          "quaternion": [
            -0.06243753420025188,
            0.319551863657644,
            0.020656394493195625,
            0.9452838061251555
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_e2296d87200b90a0e2fada5e11c9031c",
          "url": "12-library-extra-01-hall-with-light-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_403f5ee21a3f491f73c9362f8b8297c9",
          "url": "12-library-extra-01-hall-with-light-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_30b785a4289e4cf99c99dd093f94e2ac",
        "url": "13-library-extra-02-great-hall-view.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 564.422119140625,
          "fy": 564.422119140625,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            5.817136287689209,
            0.025741458587392962
          ],
          "quaternion": [
            -0.027036019889408652,
            0.3201084614553416,
            0.00767100061417534,
            0.9469639815129247
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_88b307d6f1d0bd3401d2cec8d8b61d3a",
          "url": "13-library-extra-02-great-hall-view-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_8e9a67adefc93a25e785e2b802f02fef",
          "url": "13-library-extra-02-great-hall-view-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_57d4340f16a94c6a81ff8b0c6d9e0de3",
        "url": "14-library-extra-03-scrolls-hall-shelves.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 763.2715454101562,
          "fy": 763.2715454101562,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            2.1093828678131104,
            0.025741458587392962
          ],
          "quaternion": [
            0.11489377967110863,
            0.3183065659130158,
            -0.04292731799169395,
            0.9400199970530361
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_6d3fa3631adc3e16e71c5cededd17da9",
          "url": "14-library-extra-03-scrolls-hall-shelves-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_7ad897f31c80d2c57cba96c7f01c9428",
          "url": "14-library-extra-03-scrolls-hall-shelves-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_58e5aee270624913a960f3c8144de5c0",
        "url": "15-library-extra-04-reading-hall-lanterns.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 661.7525634765625,
          "fy": 661.7525634765625,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            1.6746423244476318,
            0.025741458587392962
          ],
          "quaternion": [
            0.011886033509470026,
            0.32026223861328007,
            -0.005539160234515104,
            0.9472381635205154
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_30100778b7ee23134c87ec494baca591",
          "url": "15-library-extra-04-reading-hall-lanterns-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_675106e62ee29a4ff38169cbfa89bb9a",
          "url": "15-library-extra-04-reading-hall-lanterns-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_9016c01985f94bcdb8b113f169e3564a",
        "url": "16-library-extra-05-dome-golden-constellation.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 663.5833129882812,
          "fy": 663.5833129882812,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            -0.7697922587394714,
            0.025741458587392962
          ],
          "quaternion": [
            0.254383151699693,
            0.3080471780001807,
            -0.08391472931783416,
            0.9128825041926102
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_5189561543041bb218991a56626785e4",
          "url": "16-library-extra-05-dome-golden-constellation-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_730094f779990f76bac18b6dd0de18c3",
          "url": "16-library-extra-05-dome-golden-constellation-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_0184daafaf544878807e7d25ec1fee05",
        "url": "17-library-extra-06-scroll-unfurling.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 865.1965942382812,
          "fy": 865.1965942382812,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            0.9292972087860107,
            0.025741458587392962
          ],
          "quaternion": [
            0.11297863829831016,
            0.3180340862193606,
            -0.03869703349317964,
            0.9405278767212079
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_9cdc3b3fee83bc0487cce181f45cc005",
          "url": "17-library-extra-06-scroll-unfurling-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_b6c523c2350d8c220bdf44d5a57fd6f2",
          "url": "17-library-extra-06-scroll-unfurling-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_63ab71aed70d45cc835bf5123c0f4588",
        "url": "18-library-extra-07-open-book.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 1021.1286010742188,
          "fy": 1021.1286010742188,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            1.1948953866958618,
            0.025741458587392962
          ],
          "quaternion": [
            0.008969104939210222,
            0.3202561798272114,
            -0.0028386206391367293,
            0.9472842639207818
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_90f03764f950209a20cad94dc4ae362f",
          "url": "18-library-extra-07-open-book-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_9acf3ed0f0a0efa865f7a2547e5ebf8a",
          "url": "18-library-extra-07-open-book-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_6b70f2b29e70403fa918a0d22b707eab",
        "url": "19-library-extra-08-golden-light.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 1024.5279541015625,
          "fy": 1024.5279541015625,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            1.2476290464401245,
            0.025741458587392962
          ],
          "quaternion": [
            0.06292553518955617,
            0.31967545313329165,
            -0.02335728824758629,
            0.9451467710206981
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_9f227d430902e2d384f6fa19701c7359",
          "url": "19-library-extra-08-golden-light-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_007ea1a25b941045f51d754f80b3c648",
          "url": "19-library-extra-08-golden-light-depth.exr"
        }
      }
    },
    {
      "imageAsset": {
        "assetId": "asset_7cc1a2d6f5aac1f3514071d18aa98a07",
        "url": "20-view.png"
      },
      "camera": {
        "intrinsics": {
          "fx": 768.4472884640348,
          "fy": 768.4472884640348,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            3,
            2.5,
            4
          ],
          "quaternion": [
            -0.15543273374268138,
            0.3159316029799364,
            0.0525487211763253,
            0.9344873029755607
          ],
          "coordinateSystem": "rub"
        }
      },
      "depth": {
        "confidenceAsset": {
          "assetId": "asset_5a067e943030fd60ce9f424192746adc",
          "url": "20-view-confidence.png"
        },
        "depthAsset": {
          "assetId": "asset_fb62c1364f33868be25f9626f3b02414",
          "url": "20-view-depth.exr"
        }
      }
    }
  ],
  "prompt": "",
  "cachedCaption": {
    "text": "{\"tags\":[\"grand library\",\"magical river\",\"gothic architecture\",\"ethereal light\",\"armillary spheres\"],\"short_caption\":\"A grand, multi-level gothic library is bisected by a glowing, ethereal river of light flowing under stone bridges.\",\"long_caption\":\"A vast library hall with soaring vaulted ceilings and dark wood bookshelves is illuminated by brilliant shafts of sunlight and a magical river of golden light. This ethereal current flows through the center of the space, passing under ornate stone footbridges and swirling with glittering particles. Ornate golden armillary spheres and celestial models hang suspended from the gothic arches. Massive bookshelves filled with leather-bound volumes line the stone walls, accented by intricate gold filigree. Numerous wooden desks with lanterns are scattered across the floor, while stone staircases connect the various mezzanine levels. The atmosphere is quiet and mystical, characterized by the contrast between the dark architectural elements and the brilliant, flowing energy.\",\"style_and_atmosphere\":\"A cinematic digital painting with a fantastical and scholarly atmosphere. The tone is awe-inspiring and mystical, emphasizing the intersection of ancient knowledge and supernatural energy.\",\"lighting\":\"Bright, warm shafts of sunlight stream through tall arched windows. The primary internal light source is a radiant golden river that casts a warm glow on the surrounding stone and wood surfaces.\",\"key_subjects_and_objects\":\"A glowing river of light flows through the central floor, characterized by swirling golden mist and sparkling embers. Large armillary spheres made of polished brass or gold hang from the ceiling, their rings interlocking at various angles. Massive, multi-story bookshelves are packed with thousands of books in shades of brown and tan. Several small wooden study desks are positioned along the walkways, each holding an open book and a lit lantern. Ornate stone bridges with carved railings span the glowing river at intervals. Tall, slender columns with gold-trimmed capitals support the vaulted ceiling arches.\",\"environment_and_layout\":\"The interior is a massive gothic hall with a symmetrical layout focused around a central aisle. Two main floors are connected by wide stone staircases, with balconies and mezzanines providing access to higher bookshelves. The floor is made of large stone tiles that reflect the light from the central stream. Tall arched windows are located at the far ends of the hall. The ceiling is composed of complex ribbed vaulting typical of gothic architecture.\",\"visible_progression\":\"no clear progression is visible across the set.\",\"text_and_ocr\":{\"verbatim_strings\":[],\"notes\":\"none\"},\"artifacts_and_overlays\":\"none\"}",
    "stale": true
  }
}
```
