"""مولّد تلقائياً — مكتبة dynamic_network_architectures لـ APL.

مكتبة dynamic_network_architectures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dynamic_network_architectures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DYNAMIC_NETWORK_ARCHITECTURES_FUNCS = {
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس": "dynamic_network_architectures.architectures.primus.Primus",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_B": "dynamic_network_architectures.architectures.primus.PrimusB",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_L": "dynamic_network_architectures.architectures.primus.PrimusL",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_M": "dynamic_network_architectures.architectures.primus.PrimusM",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_S": "dynamic_network_architectures.architectures.primus.PrimusS",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_2": "dynamic_network_architectures.architectures.primus.PrimusV2",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_2_B": "dynamic_network_architectures.architectures.primus.PrimusV2B",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_2_L": "dynamic_network_architectures.architectures.primus.PrimusV2L",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_2_M": "dynamic_network_architectures.architectures.primus.PrimusV2M",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_2_S": "dynamic_network_architectures.architectures.primus.PrimusV2S",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_2_X": "dynamic_network_architectures.architectures.primus.PrimusV2X",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_3": "dynamic_network_architectures.architectures.primus.PrimusV3",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_3_B": "dynamic_network_architectures.architectures.primus.PrimusV3B",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_3_L": "dynamic_network_architectures.architectures.primus.PrimusV3L",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_3_M": "dynamic_network_architectures.architectures.primus.PrimusV3M",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_3_S": "dynamic_network_architectures.architectures.primus.PrimusV3S",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_V_3_X": "dynamic_network_architectures.architectures.primus.PrimusV3X",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_X": "dynamic_network_architectures.architectures.primus.PrimusX",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_ريستور_فول_تسلسل": "dynamic_network_architectures.architectures.primus.Primus.restore_full_sequence",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_فوروارد": "dynamic_network_architectures.architectures.primus.Primus.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_بريموس_بريموس_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.architectures.primus.Primus.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_باتش_يمبيد": "dynamic_network_architectures.architectures.dinov2_eva.PatchEmbed",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_باتش_يمبيد_فوروارد": "dynamic_network_architectures.architectures.dinov2_eva.PatchEmbed.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_بلوك_مقطع": "dynamic_network_architectures.architectures.dinov2_eva.BlockChunk",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_بلوك_مقطع_فوروارد": "dynamic_network_architectures.architectures.dinov2_eva.BlockChunk.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_دينوف_2_بريموس_ينك_L": "dynamic_network_architectures.architectures.dinov2_eva.Dinov2PrimusEncL",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_كونفيرت_ديم_إلى_كونف_وب": "dynamic_network_architectures.architectures.dinov2_eva.convert_dim_to_conv_op",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا": "dynamic_network_architectures.architectures.dinov2_eva.Eva",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_اتينتيون": "dynamic_network_architectures.architectures.dinov2_eva.EvaAttention",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_اتينتيون_فوروارد": "dynamic_network_architectures.architectures.dinov2_eva.EvaAttention.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_بريبار_توكينس_ويث_ماسكس": "dynamic_network_architectures.architectures.dinov2_eva.Eva.prepare_tokens_with_masks",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_بلوك": "dynamic_network_architectures.architectures.dinov2_eva.EvaBlock",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_بلوك_فوروارد": "dynamic_network_architectures.architectures.dinov2_eva.EvaBlock.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_جمّع_ماتشير": "dynamic_network_architectures.architectures.dinov2_eva.Eva.group_matcher",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_حمّل_بريترينيد_ويغتس": "dynamic_network_architectures.architectures.dinov2_eva.Eva.load_pretrained_weights",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_ضبط_جراد_تشيكبوينتينج": "dynamic_network_architectures.architectures.dinov2_eva.Eva.set_grad_checkpointing",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_فوروارد": "dynamic_network_architectures.architectures.dinov2_eva.Eva.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_فوروارد_فيتوريس": "dynamic_network_architectures.architectures.dinov2_eva.Eva.forward_features",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_فوروارد_فيتوريس_قائمة": "dynamic_network_architectures.architectures.dinov2_eva.Eva.forward_features_list",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_نو_ويغت_ديكي": "dynamic_network_architectures.architectures.dinov2_eva.Eva.no_weight_decay",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_ونتشونك_حالة_قاموس": "dynamic_network_architectures.architectures.dinov2_eva.Eva.unchunk_state_dict",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_ويث_تشونكينج": "dynamic_network_architectures.architectures.dinov2_eva.EvaWithChunking",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_ويث_تشونكينج_فوروارد": "dynamic_network_architectures.architectures.dinov2_eva.EvaWithChunking.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_ويث_تشونكينج_فوروارد_فيتوريس": "dynamic_network_architectures.architectures.dinov2_eva.EvaWithChunking.forward_features",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_يفا_ينتيربولات_بوس_ينكودينج_3_د": "dynamic_network_architectures.architectures.dinov2_eva.Eva.interpolate_pos_encoding_3d",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_دينوف_2_يفا_ينيت_ويغتس_هي": "dynamic_network_architectures.architectures.dinov2_eva.InitWeights_He",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_152": "dynamic_network_architectures.architectures.resnet.ResNet152",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_152_CIFAR": "dynamic_network_architectures.architectures.resnet.ResNet152_CIFAR",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_152_بن": "dynamic_network_architectures.architectures.resnet.ResNet152bn",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_152_بن_CIFAR": "dynamic_network_architectures.architectures.resnet.ResNet152bn_CIFAR",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_18": "dynamic_network_architectures.architectures.resnet.ResNet18",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_18_CIFAR": "dynamic_network_architectures.architectures.resnet.ResNet18_CIFAR",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_34": "dynamic_network_architectures.architectures.resnet.ResNet34",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_34_CIFAR": "dynamic_network_architectures.architectures.resnet.ResNet34_CIFAR",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_50": "dynamic_network_architectures.architectures.resnet.ResNet50",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_50_CIFAR": "dynamic_network_architectures.architectures.resnet.ResNet50_CIFAR",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_50_بن": "dynamic_network_architectures.architectures.resnet.ResNet50bn",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_50_بن_CIFAR": "dynamic_network_architectures.architectures.resnet.ResNet50bn_CIFAR",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_D": "dynamic_network_architectures.architectures.resnet.ResNetD",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ريسنيت_ريس_نيت_D_فوروارد": "dynamic_network_architectures.architectures.resnet.ResNetD.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_فج_VGG": "dynamic_network_architectures.architectures.vgg.VGG",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_فج_VGG16": "dynamic_network_architectures.architectures.vgg.VGG16",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_فج_VGG16_سيفار": "dynamic_network_architectures.architectures.vgg.VGG16_cifar",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_فج_VGG19": "dynamic_network_architectures.architectures.vgg.VGG19",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_فج_VGG19_سيفار": "dynamic_network_architectures.architectures.vgg.VGG19_cifar",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_فج_VGG_فوروارد": "dynamic_network_architectures.architectures.vgg.VGG.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_فج_VGG_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.architectures.vgg.VGG.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_مجرد_ارتش_تيست_سوبمودوليس_لودابل": "dynamic_network_architectures.architectures.abstract_arch.test_submodules_loadable",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_مجرد_ارتش_مجرد_ديناميك_نيتورك_ارتشيتيكتوريس": "dynamic_network_architectures.architectures.abstract_arch.AbstractDynamicNetworkArchitectures",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_بلين_كونف_U_نيت": "dynamic_network_architectures.architectures.unet.PlainConvUNet",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_بلين_كونف_U_نيت_فوروارد": "dynamic_network_architectures.architectures.unet.PlainConvUNet.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_بلين_كونف_U_نيت_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.architectures.unet.PlainConvUNet.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_بلين_كونف_U_نيت_ينيتياليز": "dynamic_network_architectures.architectures.unet.PlainConvUNet.initialize",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_U_نيت": "dynamic_network_architectures.architectures.unet.ResidualUNet",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_U_نيت_فوروارد": "dynamic_network_architectures.architectures.unet.ResidualUNet.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_U_نيت_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.architectures.unet.ResidualUNet.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_U_نيت_ينيتياليز": "dynamic_network_architectures.architectures.unet.ResidualUNet.initialize",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_ينكودير_U_نيت": "dynamic_network_architectures.architectures.unet.ResidualEncoderUNet",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_ينكودير_U_نيت_فوروارد": "dynamic_network_architectures.architectures.unet.ResidualEncoderUNet.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_ينكودير_U_نيت_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.architectures.unet.ResidualEncoderUNet.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ارتشيتيكتوريس_ونيت_ريسيدوال_ينكودير_U_نيت_ينيتياليز": "dynamic_network_architectures.architectures.unet.ResidualEncoderUNet.initialize",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_ديكود": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchDecode",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_ديكود_فوروارد": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchDecode.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_يمبيد": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchEmbed",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_يمبيد_ديبير": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchEmbed_deeper",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_يمبيد_ديبير_فوروارد": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchEmbed_deeper.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_يمبيد_ديبير_كونتروليد": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchEmbedDeeperControlled",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_يمبيد_ديبير_كونتروليد_فوروارد": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchEmbedDeeperControlled.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_باتش_يمبيد_فوروارد": "dynamic_network_architectures.building_blocks.patch_encode_decode.PatchEmbed.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_لير_نورم_ند": "dynamic_network_architectures.building_blocks.patch_encode_decode.LayerNormNd",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_باتش_ينكود_ديكود_لير_نورم_ند_فوروارد": "dynamic_network_architectures.building_blocks.patch_encode_decode.LayerNormNd.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_بلين_كونف_ينكودير_بلين_كونف_ينكودير": "dynamic_network_architectures.building_blocks.plain_conv_encoder.PlainConvEncoder",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_بلين_كونف_ينكودير_بلين_كونف_ينكودير_فوروارد": "dynamic_network_architectures.building_blocks.plain_conv_encoder.PlainConvEncoder.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_بلين_كونف_ينكودير_بلين_كونف_ينكودير_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.plain_conv_encoder.PlainConvEncoder.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريجولاريزاتيون_أسقط_مسار": "dynamic_network_architectures.building_blocks.regularization.DropPath",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريجولاريزاتيون_أسقط_مسار_2": "dynamic_network_architectures.building_blocks.regularization.drop_path",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريجولاريزاتيون_أسقط_مسار_فوروارد": "dynamic_network_architectures.building_blocks.regularization.DropPath.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريجولاريزاتيون_سكويز_يكسيت": "dynamic_network_architectures.building_blocks.regularization.SqueezeExcite",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريجولاريزاتيون_سكويز_يكسيت_فوروارد": "dynamic_network_architectures.building_blocks.regularization.SqueezeExcite.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريجولاريزاتيون_ماك_ديفيسيبل": "dynamic_network_architectures.building_blocks.regularization.make_divisible",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_باسيك_بلوك_D": "dynamic_network_architectures.building_blocks.residual.BasicBlockD",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_باسيك_بلوك_D_فوروارد": "dynamic_network_architectures.building_blocks.residual.BasicBlockD.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_باسيك_بلوك_D_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.residual.BasicBlockD.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_بوتلينيك_D": "dynamic_network_architectures.building_blocks.residual.BottleneckD",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_بوتلينيك_D_فوروارد": "dynamic_network_architectures.building_blocks.residual.BottleneckD.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_بوتلينيك_D_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.residual.BottleneckD.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_ستاكيد_ريسيدوال_بلوكس": "dynamic_network_architectures.building_blocks.residual.StackedResidualBlocks",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_ستاكيد_ريسيدوال_بلوكس_فوروارد": "dynamic_network_architectures.building_blocks.residual.StackedResidualBlocks.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_ستاكيد_ريسيدوال_بلوكس_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.residual.StackedResidualBlocks.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_ينكوديرس_ريسيدوال_ينكودير": "dynamic_network_architectures.building_blocks.residual_encoders.ResidualEncoder",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_ينكوديرس_ريسيدوال_ينكودير_فوروارد": "dynamic_network_architectures.building_blocks.residual_encoders.ResidualEncoder.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ريسيدوال_ينكوديرس_ريسيدوال_ينكودير_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.residual_encoders.ResidualEncoder.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_سيمبل_كونف_بلوكس_ستاكيد_كونف_بلوكس": "dynamic_network_architectures.building_blocks.simple_conv_blocks.StackedConvBlocks",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_سيمبل_كونف_بلوكس_ستاكيد_كونف_بلوكس_فوروارد": "dynamic_network_architectures.building_blocks.simple_conv_blocks.StackedConvBlocks.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_سيمبل_كونف_بلوكس_ستاكيد_كونف_بلوكس_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.simple_conv_blocks.StackedConvBlocks.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_سيمبل_كونف_بلوكس_كونف_دروباوت_نورم_ري_LU": "dynamic_network_architectures.building_blocks.simple_conv_blocks.ConvDropoutNormReLU",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_سيمبل_كونف_بلوكس_كونف_دروباوت_نورم_ري_LU_فوروارد": "dynamic_network_architectures.building_blocks.simple_conv_blocks.ConvDropoutNormReLU.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_سيمبل_كونف_بلوكس_كونف_دروباوت_نورم_ري_LU_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.simple_conv_blocks.ConvDropoutNormReLU.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_جلب_افتراضي_نيتورك_إعداد": "dynamic_network_architectures.building_blocks.helper.get_default_network_config",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_جلب_ماتشينج_باتشنورم": "dynamic_network_architectures.building_blocks.helper.get_matching_batchnorm",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_جلب_ماتشينج_بول_وب": "dynamic_network_architectures.building_blocks.helper.get_matching_pool_op",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_جلب_ماتشينج_دروباوت": "dynamic_network_architectures.building_blocks.helper.get_matching_dropout",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_جلب_ماتشينج_كونفترانسب": "dynamic_network_architectures.building_blocks.helper.get_matching_convtransp",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_جلب_ماتشينج_ينستانسينورم": "dynamic_network_architectures.building_blocks.helper.get_matching_instancenorm",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_كونفيرت_ديم_إلى_كونف_وب": "dynamic_network_architectures.building_blocks.helper.convert_dim_to_conv_op",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_كونفيرت_كونف_وب_إلى_ديم": "dynamic_network_architectures.building_blocks.helper.convert_conv_op_to_dim",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_هيلبير_ميب_كونفيرت_سكالار_إلى_قائمة": "dynamic_network_architectures.building_blocks.helper.maybe_convert_scalar_to_list",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ونيت_ديكودير_U_نيت_ديكودير": "dynamic_network_architectures.building_blocks.unet_decoder.UNetDecoder",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ونيت_ديكودير_U_نيت_ديكودير_فوروارد": "dynamic_network_architectures.building_blocks.unet_decoder.UNetDecoder.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ونيت_ديكودير_U_نيت_ديكودير_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.unet_decoder.UNetDecoder.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ونيت_ريسيدوال_ديكودير_U_نيت_ريس_ديكودير": "dynamic_network_architectures.building_blocks.unet_residual_decoder.UNetResDecoder",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ونيت_ريسيدوال_ديكودير_U_نيت_ريس_ديكودير_فوروارد": "dynamic_network_architectures.building_blocks.unet_residual_decoder.UNetResDecoder.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_ونيت_ريسيدوال_ديكودير_U_نيت_ريس_ديكودير_كومبوت_كونف_فيتور_طبّق_حجم": "dynamic_network_architectures.building_blocks.unet_residual_decoder.UNetResDecoder.compute_conv_feature_map_size",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_يفا_يفا": "dynamic_network_architectures.building_blocks.eva.Eva",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_يفا_يفا_جمّع_ماتشير": "dynamic_network_architectures.building_blocks.eva.Eva.group_matcher",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_يفا_يفا_ضبط_جراد_تشيكبوينتينج": "dynamic_network_architectures.building_blocks.eva.Eva.set_grad_checkpointing",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_يفا_يفا_فوروارد": "dynamic_network_architectures.building_blocks.eva.Eva.forward",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_يفا_يفا_فوروارد_فيتوريس": "dynamic_network_architectures.building_blocks.eva.Eva.forward_features",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_يفا_يفا_فيكس_ينيت_ويغت": "dynamic_network_architectures.building_blocks.eva.Eva.fix_init_weight",
    "ديناميك_نيتورك_ارتشيتيكتوريس_بويلدينج_بلوكس_يفا_يفا_نو_ويغت_ديكي": "dynamic_network_architectures.building_blocks.eva.Eva.no_weight_decay",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ينيتياليزاتيون_ويغت_ينيت_ينيت_آخر_بن_قبل_أضف_إلى_0": "dynamic_network_architectures.initialization.weight_init.init_last_bn_before_add_to_0",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ينيتياليزاتيون_ويغت_ينيت_ينيت_ويغتس_كسافير_ونيفورم": "dynamic_network_architectures.initialization.weight_init.InitWeights_XavierUniform",
    "ديناميك_نيتورك_ارتشيتيكتوريس_ينيتياليزاتيون_ويغت_ينيت_ينيت_ويغتس_هي": "dynamic_network_architectures.initialization.weight_init.InitWeights_He",
}

DYNAMIC_NETWORK_ARCHITECTURES_CONSTS = {
}

IMPORT_MODULES = ['dynamic_network_architectures', 'dynamic_network_architectures.architectures.abstract_arch', 'dynamic_network_architectures.architectures.dinov2_eva', 'dynamic_network_architectures.architectures.primus', 'dynamic_network_architectures.architectures.resnet', 'dynamic_network_architectures.architectures.unet', 'dynamic_network_architectures.architectures.vgg', 'dynamic_network_architectures.building_blocks.eva', 'dynamic_network_architectures.building_blocks.helper', 'dynamic_network_architectures.building_blocks.patch_encode_decode', 'dynamic_network_architectures.building_blocks.plain_conv_encoder', 'dynamic_network_architectures.building_blocks.regularization', 'dynamic_network_architectures.building_blocks.residual', 'dynamic_network_architectures.building_blocks.residual_encoders', 'dynamic_network_architectures.building_blocks.simple_conv_blocks', 'dynamic_network_architectures.building_blocks.unet_decoder', 'dynamic_network_architectures.building_blocks.unet_residual_decoder', 'dynamic_network_architectures.initialization.weight_init']
IMPORT_CHECK = r"(?<![\w.])(?:dynamic_network_architectures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DYNAMIC_NETWORK_ARCHITECTURES_HELP = [
    "# dynamic_network_architectures - مكتبة dynamic_network_architectures للغة APL",
]

_DYNAMIC_NETWORK_ARCHITECTURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dynamic_network_architectures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DYNAMIC_NETWORK_ARCHITECTURES_CONSTS:
        return DYNAMIC_NETWORK_ARCHITECTURES_CONSTS[word]
    if word in DYNAMIC_NETWORK_ARCHITECTURES_FUNCS:
        return DYNAMIC_NETWORK_ARCHITECTURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DYNAMIC_NETWORK_ARCHITECTURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DYNAMIC_NETWORK_ARCHITECTURES_TOKEN.sub(_dynamic_network_architectures_replace, text)
