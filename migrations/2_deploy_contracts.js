const ApkSignatureStore = artifacts.require("ApkSignatureStore");

module.exports = function (deployer) {
  deployer.deploy(ApkSignatureStore);
};

