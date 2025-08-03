// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ApkSignatureStore {
    struct ApkSignature {
        string fileName;
        string hashValue;
        string features;
        string apkType;
    }

    mapping(string => ApkSignature) private signatures;

    function storeSignature(string memory fileName, string memory hashValue, string memory features, string memory apkType) public {
        signatures[hashValue] = ApkSignature(fileName, hashValue, features, apkType);
    }

    function checkSignature(string memory hashValue) public view returns (string memory fileName, string memory features, string memory apkType) {
        ApkSignature memory signature = signatures[hashValue];
        return (signature.fileName, signature.features, signature.apkType);
    }
}




